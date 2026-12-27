"""Engine freeze. `python tools/check_freeze.py` checks every frozen file against docs/FREEZE.json and the snapshot
against its manifest; any difference -> exit 1 (the daily workflow stops before touching data).
`python tools/check_freeze.py --write` creates docs/FREEZE.json (done once, at delivery)."""
import datetime as dt, hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
FROZEN = ["config.yaml", "run.py", "requirements.txt", "ewc/__init__.py", "ewc/counting.py", "ewc/data.py", "ewc/engine.py",
          "ewc/pivots.py", "ewc/sealedlog.py", "tools/build_snapshot.py", "tools/update_data.py", "tools/check_freeze.py",
          "report/make_report.py", "tests/test_repaint.py",
          "site_build/build.py", "pine/pine_mirror.py", "pine/ewc_wave3.pine"]   # the last three added in Addendum H
PATH = os.path.join(ROOT, "docs", "FREEZE.json")


def sha(p):
    # line endings normalised so a Windows and a Linux checkout give the same fingerprint
    return hashlib.sha256(open(os.path.join(ROOT, p), "rb").read().replace(b"\r\n", b"\n")).hexdigest()


def compute():
    files = {p: sha(p) for p in FROZEN}
    fp = hashlib.sha256("".join(f"{p}:{h}\n" for p, h in files.items()).encode()).hexdigest()
    return files, fp


def main():
    from ewc import data as D
    files, fp = compute()
    if "--write" in sys.argv:
        from ewc import sealedlog as S
        rows = S.read(os.path.join(ROOT, "log", "events.jsonl"))
        man = json.load(open(os.path.join(ROOT, "snapshot", "manifest.json"), encoding="utf-8"))
        json.dump({"frozen_at_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"), "fingerprint": fp,
                   "files": files, "snapshot_zip_sha256": "9043f4ce994e818ffbbf9b9d71babb983e20ec2e2552a39eef52be9c386270a0",
                   "snapshot_files": {k: v["sha256"] for k, v in man["files"].items()},
                   "log_at_freeze": {"rows": len(rows), "head_hash": rows[-1]["hash"]},
                   "pine_sha256": sha("pine/ewc_wave3.pine")}, open(PATH, "w", encoding="utf-8"), indent=1)
        print("FREEZE written:", fp)
        return
    D.verify_snapshot()
    fz = json.load(open(PATH, encoding="utf-8"))
    bad = [p for p in FROZEN if fz["files"].get(p) != files[p]]
    if bad or fz["fingerprint"] != fp:
        print("FREEZE BROKEN — changed files:", bad)
        sys.exit(1)
    print("freeze OK", fp)


if __name__ == "__main__":
    main()
