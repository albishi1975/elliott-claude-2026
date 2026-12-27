"""Build the frozen data snapshot shared by both competitors.

Run:  python tools/build_snapshot.py            (all stages; caches market-cap lookups)
Output: snapshot/universe.csv, daily.parquet, weekly.parquet, hourly.parquet, m15.parquet, manifest.json

Policy (also written into manifest.json):
- Source: Yahoo Finance via yfinance. OHLC split-adjusted, NOT dividend-adjusted (auto_adjust=False, Close column).
- Daily from 2015-01-01. Weekly built from daily (Mon-Fri week), completed weeks only, bar time = first trading day.
- Hourly and 15m: regular hours only (prepost=False), everything yfinance serves (about 730 and 60 days).
- Universe: SPY QQQ DIA IWM + the 50 largest S&P 500 companies by market cap on 2022-12-30.
  Pool = S&P 500 constituents listed on Wikipedia at build time. Market cap = shares outstanding nearest
  2022-12-30 (yfinance get_shares_full) x unadjusted close of 2022-12-30. One line per company (GOOG dropped).
"""
import datetime as dt, hashlib, io, json, os, sys, time
import numpy as np, pandas as pd, requests, yfinance as yf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "snapshot")
CACHE = os.path.join(OUT, "_cache")
os.makedirs(CACHE, exist_ok=True)
ETFS = ["SPY", "QQQ", "DIA", "IWM"]
CAP_DATE = "2022-12-30"
UA = {"User-Agent": "Mozilla/5.0 (snapshot-builder)"}
NY = "America/New_York"


def log(*a):
    msg = " ".join(str(x) for x in a)
    print(msg, flush=True)
    with open(os.path.join(OUT, "build_log.txt"), "a", encoding="utf-8") as f:
        f.write(msg + "\n")


def sp500_pool():
    p = os.path.join(CACHE, "sp500_wikipedia.csv")
    if os.path.exists(p):
        return pd.read_csv(p)
    html = requests.get("https://en.wikipedia.org/wiki/List_of_S%26P_500_companies", headers=UA, timeout=30).text
    t = pd.read_html(io.StringIO(html))[0]
    t = t.rename(columns={"Symbol": "symbol", "Security": "name", "GICS Sector": "sector"})[["symbol", "name", "sector"]]
    t["symbol"] = t["symbol"].str.replace(".", "-", regex=False)
    t.to_csv(p, index=False)
    return t


def caps_2022(pool):
    p = os.path.join(CACHE, "caps_2022.json")
    done = json.load(open(p)) if os.path.exists(p) else {}
    syms = [s for s in pool["symbol"] if s not in done]
    if syms:
        px = yf.download(syms, start="2022-12-20", end="2023-01-04", auto_adjust=False, actions=False,
                         group_by="ticker", progress=False, threads=True)
    for i, s in enumerate(syms):
        rec = {"symbol": s}
        try:
            close = float(px[s]["Close"].loc[:CAP_DATE].dropna().iloc[-1])
            tk = yf.Ticker(s)
            spl = tk.splits
            spl = spl[spl.index.tz_convert(None) > pd.Timestamp(CAP_DATE) + pd.Timedelta(days=1)] if len(spl) else spl
            factor = float(np.prod(spl.values)) if len(spl) else 1.0
            sh = tk.get_shares_full(start="2022-09-01", end="2023-04-30")
            sh = sh[~sh.index.duplicated(keep="last")].sort_index()
            idx = sh.index.tz_convert(None)
            before = sh[idx <= pd.Timestamp(CAP_DATE) + pd.Timedelta(days=1)]
            pick = before.iloc[-1] if len(before) else sh.iloc[0]
            pick_date = (before.index[-1] if len(before) else sh.index[0]).strftime("%Y-%m-%d")
            rec.update(adj_close=close, split_factor_after=factor, raw_close=close * factor,
                       shares=float(pick), shares_date=pick_date, cap=close * factor * float(pick))
        except Exception as e:
            rec["error"] = repr(e)[:200]
        done[s] = rec
        if i % 25 == 0:
            log("caps", i, "/", len(syms), s, rec.get("cap"))
            json.dump(done, open(p, "w"), indent=0)
        time.sleep(0.15)
    json.dump(done, open(p, "w"), indent=0)
    return done


def universe():
    p = os.path.join(OUT, "universe.csv")
    pool = sp500_pool()
    caps = caps_2022(pool)
    df = pool.merge(pd.DataFrame(caps.values()), on="symbol", how="left")
    errs = df[df["cap"].isna()]
    if len(errs):
        log("no cap for", len(errs), "symbols:", " ".join(errs["symbol"].tolist()))
    df = df[df["symbol"] != "GOOG"].dropna(subset=["cap"]).sort_values("cap", ascending=False)
    top = df.head(50).copy()
    top["rank_2022_12_30"] = range(1, 51)
    etf = pd.DataFrame({"symbol": ETFS, "name": ["SPDR S&P 500", "Invesco QQQ", "SPDR Dow Jones", "iShares Russell 2000"],
                        "sector": "ETF"})
    u = pd.concat([etf, top[["symbol", "name", "sector", "rank_2022_12_30", "cap", "shares", "shares_date",
                             "raw_close", "split_factor_after"]]], ignore_index=True)
    u.to_csv(p, index=False)
    df.head(70).to_csv(os.path.join(OUT, "universe_rank_top70.csv"), index=False)
    log("universe:", len(u), "symbols; 50th cap", round(top["cap"].iloc[-1] / 1e9, 1), "bn; 51st",
        round(df["cap"].iloc[50] / 1e9, 1), "bn", df["symbol"].iloc[50])
    return u


def _long(px, syms, kind):
    rows = []
    for s in syms:
        try:
            d = px[s] if len(syms) > 1 else px
        except KeyError:
            log("missing", kind, s)
            continue
        d = d[["Open", "High", "Low", "Close", "Volume"]].dropna(subset=["Open", "High", "Low", "Close"]).copy()
        d.columns = ["open", "high", "low", "close", "volume"]
        idx = d.index
        if kind == "daily":
            d.insert(0, "time", idx.strftime("%Y-%m-%d"))
        else:
            idx = idx.tz_convert(NY) if idx.tz is not None else idx
            d.insert(0, "time", idx.strftime("%Y-%m-%d %H:%M"))
        d.insert(0, "symbol", s)
        d = d.drop_duplicates("time", keep="last")
        rows.append(d.reset_index(drop=True))
    out = pd.concat(rows, ignore_index=True)
    out["volume"] = out["volume"].fillna(0).astype("int64")
    for c in ["open", "high", "low", "close"]:
        out[c] = out[c].astype("float64").round(6)
    return out.sort_values(["symbol", "time"]).reset_index(drop=True)


def now_ny():
    return pd.Timestamp.now(tz=NY).tz_localize(None)


def drop_incomplete(df, kind, now):
    if kind == "daily":
        t = pd.to_datetime(df["time"]) + pd.Timedelta(hours=16, minutes=15)
    else:
        step = pd.Timedelta(minutes=60 if kind == "hourly" else 15)
        t = pd.to_datetime(df["time"]) + step
    return df[t <= now].reset_index(drop=True)


def weekly_from_daily(d, now):
    d = d.copy()
    t = pd.to_datetime(d["time"])
    d["wk"] = (t - pd.to_timedelta(t.dt.weekday, unit="D")).dt.strftime("%Y-%m-%d")
    g = d.groupby(["symbol", "wk"], sort=True)
    w = g.agg(time=("time", "first"), open=("open", "first"), high=("high", "max"), low=("low", "min"),
              close=("close", "last"), volume=("volume", "sum")).reset_index()
    fri_close = pd.to_datetime(w["wk"]) + pd.Timedelta(days=4, hours=16, minutes=15)
    w = w[fri_close <= now].drop(columns="wk")
    return w[["symbol", "time", "open", "high", "low", "close", "volume"]].reset_index(drop=True)


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    u = universe()
    syms = u["symbol"].tolist()
    now = now_ny()
    log("download daily", len(syms))
    d = _long(yf.download(syms, start="2015-01-01", auto_adjust=False, actions=False, group_by="ticker",
                          progress=False, threads=True), syms, "daily")
    d = drop_incomplete(d, "daily", now)
    log("download hourly")
    h = _long(yf.download(syms, period="730d", interval="60m", auto_adjust=False, actions=False, prepost=False,
                          group_by="ticker", progress=False, threads=True), syms, "hourly")
    h = drop_incomplete(h, "hourly", now)
    log("download 15m")
    m = _long(yf.download(syms, period="60d", interval="15m", auto_adjust=False, actions=False, prepost=False,
                          group_by="ticker", progress=False, threads=True), syms, "m15")
    m = drop_incomplete(m, "m15", now)
    w = weekly_from_daily(d, now)
    files = {}
    for name, df in [("daily", d), ("weekly", w), ("hourly", h), ("m15", m)]:
        p = os.path.join(OUT, name + ".parquet")
        df.to_parquet(p, engine="pyarrow", index=False)
        per = df.groupby("symbol")["time"].agg(["first", "last", "count"])
        files[name + ".parquet"] = {"sha256": sha(p), "rows": int(len(df)), "symbols": int(df["symbol"].nunique()),
                                    "first": str(df["time"].min()), "last": str(df["time"].max()),
                                    "bars_min": int(per["count"].min()), "bars_max": int(per["count"].max())}
        log(name, files[name + ".parquet"])
    files["universe.csv"] = {"sha256": sha(os.path.join(OUT, "universe.csv")), "rows": int(len(u))}
    man = {"built_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"),
           "built_at_new_york": now.strftime("%Y-%m-%d %H:%M"), "yfinance": yf.__version__,
           "script_sha256": sha(os.path.abspath(__file__)), "policy": __doc__.split("Policy")[1].strip(),
           "files": files}
    json.dump(man, open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    log("done")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "universe":
        universe()
    else:
        main()
