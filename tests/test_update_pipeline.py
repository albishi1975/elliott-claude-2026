"""End-to-end test of the daily update, in a temporary copy of the project.
1) Cut the snapshot at CUT (completed bars only), 2) run the engine, 3) run tools/update_data.py (downloads the bars
after CUT), 4) run the engine again: the update must pass the prefix check, 5) compare the appended bars with the real
snapshot rows for the same dates. Usage: python tests/test_update_pipeline.py [CUT=2026-12-17]"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUT = sys.argv[1] if len(sys.argv) > 1 else "2026-12-17"


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def main():
    tmp = tempfile.mkdtemp(prefix="ewc_upd_")
    for x in ("ewc", "tools", "report", "site_build"):
        shutil.copytree(os.path.join(ROOT, x), os.path.join(tmp, x), ignore=shutil.ignore_patterns("__pycache__"))
    for x in ("run.py", "config.yaml"):
        shutil.copy(os.path.join(ROOT, x), tmp)
    os.makedirs(os.path.join(tmp, "snapshot"))
    os.makedirs(os.path.join(tmp, "log"))
    os.makedirs(os.path.join(tmp, "out"))
    shutil.copy(os.path.join(ROOT, "snapshot", "universe.csv"), os.path.join(tmp, "snapshot"))
    man = json.load(open(os.path.join(ROOT, "snapshot", "manifest.json"), encoding="utf-8"))
    real = {}
    for fr in ("daily", "weekly", "hourly", "m15"):
        df = pd.read_parquet(os.path.join(ROOT, "snapshot", fr + ".parquet"))
        real[fr] = df
        if fr == "weekly":  # weeks complete by CUT's close
            wk_end = pd.to_datetime(df["time"]) - pd.to_timedelta(pd.to_datetime(df["time"]).dt.weekday, unit="D") + pd.Timedelta(days=4)
            keep = wk_end <= pd.Timestamp(CUT)
        else:
            keep = df["time"].str[:10] <= CUT
        p = os.path.join(tmp, "snapshot", fr + ".parquet")
        df[keep].reset_index(drop=True).to_parquet(p, engine="pyarrow", index=False)
        man["files"][fr + ".parquet"].update(sha256=sha(p), last=str(df[keep]["time"].max()))
    man["files"]["universe.csv"]["sha256"] = sha(os.path.join(tmp, "snapshot", "universe.csv"))
    json.dump(man, open(os.path.join(tmp, "snapshot", "manifest.json"), "w", encoding="utf-8"), indent=1)
    py = [sys.executable, "-X", "utf8"]
    run = lambda *a: subprocess.run(py + list(a), cwd=tmp, capture_output=True, text=True, encoding="utf-8")
    r1 = run("run.py", "engine")
    n1 = sum(1 for _ in open(os.path.join(tmp, "log", "events.jsonl"), encoding="utf-8"))
    r2 = run("tools/update_data.py")
    r3 = run("run.py", "engine")
    n3 = sum(1 for _ in open(os.path.join(tmp, "log", "events.jsonl"), encoding="utf-8"))
    print("base engine:", r1.stdout.strip().splitlines()[-1] if r1.stdout else r1.stderr[-500:])
    print("update:", "\n  ".join(r2.stdout.strip().splitlines()[-6:]), r2.stderr[-800:] if r2.returncode else "")
    print("engine after update:", (r3.stdout.strip().splitlines() or [""])[-1], r3.stderr[-800:] if r3.returncode else "")
    print(f"log rows {n1} -> {n3}; prefix check passed: {r3.returncode == 0}")
    for fr in ("daily", "weekly", "hourly", "m15"):
        p = os.path.join(tmp, "store", fr + ".parquet")
        if not os.path.exists(p):
            print(fr, "nothing appended")
            continue
        a = pd.read_parquet(p)
        b = real[fr].merge(a[["symbol", "time"]], on=["symbol", "time"])
        m = a.merge(b, on=["symbol", "time"], suffixes=("_new", "_snap"))
        diff = max((m[c + "_new"] - m[c + "_snap"]).abs().max() for c in ("open", "high", "low", "close")) if len(m) else None
        extra = len(a) - len(m)
        print(f"{fr}: appended {len(a)} bars, {len(m)} also in the real snapshot, {extra} not in it; max price difference {diff}")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
