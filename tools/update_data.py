"""Daily update: append bars completed since the last stored bar to store/<frame>.parquet. A stored bar is never edited.

Same download and cleaning as the snapshot builder (its own functions are imported): yfinance, split-adjusted OHLC,
not dividend-adjusted, New York time, regular hours, completed bars only, weekly built from daily (completed weeks only).
Split guard: yfinance prices are adjusted for splits up to the download day. If a split happened after the snapshot,
downloaded bars are put back on the snapshot's price scale (prices x ratio, volume / ratio), so stored history, the
sealed log and new bars stay on one scale. Every split applied is written to store/splits_applied.json.
"""
import datetime as dt, hashlib, json, os, sys
import numpy as np
import pandas as pd
import yfinance as yf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from build_snapshot import _long, drop_incomplete, weekly_from_daily, now_ny  # noqa: E402
from ewc import data as D  # noqa: E402

STORE = os.path.join(ROOT, "store")


def raw(frame):
    """Snapshot + store, raw values (no rounding), for 'last bar' lookups and the weekly build."""
    df = pd.read_parquet(os.path.join(D.SNAP, frame + ".parquet"))
    p = os.path.join(STORE, frame + ".parquet")
    if os.path.exists(p):
        df = pd.concat([df, pd.read_parquet(p)], ignore_index=True)
    return df


def close_of(df, frame, daily):
    if df.empty:
        return []
    return D.close_times(df.reset_index(drop=True), frame, daily if frame == "weekly" else None)


def horizon():
    """Latest close time of any stored bar. A new bar must close after it, or its log rows would sort into the old log."""
    dl = raw("daily")
    best = ""
    for fr in D.FRAMES:
        df = raw(fr)
        last = df.sort_values("time").groupby("symbol").tail(1)
        for s, g in last.groupby("symbol"):
            best = max(best, max(close_of(g, fr, dl[dl.symbol == s])))
    return best


def append(frame, new, hz, daily):
    p = os.path.join(STORE, frame + ".parquet")
    have = raw(frame)
    last = have.groupby("symbol")["time"].max()
    new = new[new["time"] > new["symbol"].map(last).fillna("")].reset_index(drop=True)
    if not new.empty:
        keep = []
        for s, g in new.groupby("symbol", sort=False):
            ct = close_of(g, frame, daily[daily.symbol == s])
            keep += [i for i, c in zip(g.index, ct) if c > hz]
        late = len(new) - len(keep)
        if late:
            print(frame, "skipped", late, "late bars closing at or before", hz)
        new = new.loc[sorted(keep)]
    if new.empty:
        print(frame, "no new bars")
        return 0
    old = pd.read_parquet(p) if os.path.exists(p) else new.iloc[0:0]
    out = pd.concat([old, new], ignore_index=True).sort_values(["symbol", "time"]).reset_index(drop=True)
    tmp = p + ".tmp"
    out.to_parquet(tmp, engine="pyarrow", index=False)
    os.replace(tmp, p)
    print(frame, "appended", len(new), "bars; last", new["time"].max())
    return len(new)


def main():
    os.makedirs(STORE, exist_ok=True)
    D.verify_snapshot()
    man = json.load(open(os.path.join(D.SNAP, "manifest.json"), encoding="utf-8"))
    snap_last = man["files"]["daily.parquet"]["last"]
    syms = D.universe()["symbol"].tolist()
    now = now_ny()
    start = (pd.Timestamp(snap_last) - pd.Timedelta(days=3)).strftime("%Y-%m-%d")
    # daily, with split events since the snapshot
    px = yf.download(syms, start=start, auto_adjust=False, actions=True, group_by="ticker", progress=False, threads=True)
    factor, applied = {}, []
    for s in syms:
        try:
            sp = px[s]["Stock Splits"].fillna(0)
        except KeyError:
            continue
        sp = sp[(sp > 0) & (sp.index.strftime("%Y-%m-%d") > snap_last)]
        if len(sp):
            factor[s] = float(np.prod(sp.values))
            applied += [{"symbol": s, "date": i.strftime("%Y-%m-%d"), "ratio": float(v)} for i, v in sp.items()]
    d = drop_incomplete(_long(px, syms, "daily"), "daily", now)
    h = drop_incomplete(_long(yf.download(syms, start=start, interval="60m", auto_adjust=False, actions=False,
                                          prepost=False, group_by="ticker", progress=False, threads=True),
                              syms, "hourly"), "hourly", now)
    m15_start = max(pd.Timestamp(start), pd.Timestamp(now.date()) - pd.Timedelta(days=58)).strftime("%Y-%m-%d")
    m = drop_incomplete(_long(yf.download(syms, start=m15_start, interval="15m", auto_adjust=False, actions=False,
                                          prepost=False, group_by="ticker", progress=False, threads=True),
                              syms, "m15"), "m15", now)
    for df in (d, h, m):
        for s, f in factor.items():
            k = df["symbol"] == s
            for c in ("open", "high", "low", "close"):
                df.loc[k, c] = (df.loc[k, c] * f).round(6)
            df.loc[k, "volume"] = (df.loc[k, "volume"] / f).round().astype("int64")
    hz = horizon()
    print("data horizon (latest stored close):", hz)
    dl_all = pd.concat([raw("daily"), d], ignore_index=True).drop_duplicates(["symbol", "time"])
    n = {"daily": append("daily", d, hz, dl_all), "hourly": append("hourly", h, hz, dl_all),
         "m15": append("m15", m, hz, dl_all)}
    n["weekly"] = append("weekly", weekly_from_daily(raw("daily"), now), hz, raw("daily"))
    if applied:
        p = os.path.join(STORE, "splits_applied.json")
        old = json.load(open(p)) if os.path.exists(p) else []
        keys = {(a["symbol"], a["date"]) for a in old}
        json.dump(old + [a for a in applied if (a["symbol"], a["date"]) not in keys], open(p, "w"), indent=1)
    st = {"updated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"), "appended": n, "files": {}}
    for fr in D.FRAMES:
        p = os.path.join(STORE, fr + ".parquet")
        if os.path.exists(p):
            st["files"][fr] = {"sha256": hashlib.sha256(open(p, "rb").read()).hexdigest(),
                               "rows": int(len(pd.read_parquet(p)))}
    json.dump(st, open(os.path.join(STORE, "store_manifest.json"), "w"), indent=1)
    print("done", n)


if __name__ == "__main__":
    main()
