"""Snapshot + append-only store. Snapshot files are verified against manifest.json before every run."""
import hashlib, json, os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP = os.path.join(ROOT, "snapshot")
STORE = os.path.join(ROOT, "store")
FRAMES = ["weekly", "daily", "hourly", "m15"]


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def verify_snapshot():
    man = json.load(open(os.path.join(SNAP, "manifest.json"), encoding="utf-8"))
    bad = [f for f, v in man["files"].items() if sha(os.path.join(SNAP, f)) != v["sha256"]]
    if bad:
        raise SystemExit("snapshot fingerprint mismatch: " + ", ".join(bad))
    return man


def universe():
    return pd.read_csv(os.path.join(SNAP, "universe.csv"))


def load(frame):
    df = pd.read_parquet(os.path.join(SNAP, frame + ".parquet"))
    ap = os.path.join(STORE, frame + ".parquet")
    if os.path.exists(ap):
        add = pd.read_parquet(ap)
        last = df.groupby("symbol")["time"].max()
        add = add[add["time"] > add["symbol"].map(last).fillna("")]
        df = pd.concat([df, add], ignore_index=True)
    for col in ("open", "high", "low", "close"):
        df[col] = df[col].round(4)  # source float noise (980.3200073 / 980.3199768 are both 980.32)
    return df.sort_values(["symbol", "time"]).reset_index(drop=True)


def close_times(df, frame, daily=None):
    """Time at which each bar is complete (New York), used as the issue time of what the engine says on that bar."""
    t = df["time"]
    if frame == "daily":
        return (t + " 16:00").tolist()
    if frame == "weekly":
        d = daily[["symbol", "time"]].copy()
        dt = pd.to_datetime(d["time"])
        d["wk"] = (dt - pd.to_timedelta(dt.dt.weekday, unit="D")).dt.strftime("%Y-%m-%d")
        last = d.groupby(["symbol", "wk"])["time"].max()
        wt = pd.to_datetime(t)
        wk = (wt - pd.to_timedelta(wt.dt.weekday, unit="D")).dt.strftime("%Y-%m-%d")
        return [last.get((s, w), w) + " 16:00" for s, w in zip(df["symbol"], wk)]
    step = pd.Timedelta(minutes=60 if frame == "hourly" else 15)
    st = pd.to_datetime(t)
    end = st + step
    cap = st.dt.normalize() + pd.Timedelta(hours=16)
    end = end.where(end <= cap, cap)
    return end.dt.strftime("%Y-%m-%d %H:%M").tolist()


def start_times(df, frame):
    if frame == "daily":
        return (df["time"] + " 09:30").tolist()
    if frame == "weekly":
        return (df["time"] + " 09:30").tolist()
    return df["time"].tolist()
