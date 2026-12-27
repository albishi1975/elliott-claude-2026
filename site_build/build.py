"""Build the dashboard data (site/data/) from out/ and the sealed log. Contract: site_build/DATA_CONTRACT.md"""
import datetime as dt, hashlib, json, os, re, sys, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from ewc import data as D
from ewc import sealedlog as S
import yaml

CFG = yaml.safe_load(open(os.path.join(ROOT, "config.yaml"), encoding="utf-8"))
OUT = os.path.join(ROOT, "out")
SITE = os.path.join(ROOT, "site", "data")
PT = re.compile(r"(\S+?):(\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2})?)@([\d.]+)")
KEEP = ("STATE", "COUNT_UPDATE", "COUNT_INVALIDATED", "PATTERN_COMPLETE", "WAVE_CONFIRMED", "SIGNAL_SETUP",
        "SIGNAL_CONFIRMED", "SIGNAL_ENTRY", "SIGNAL_VOID", "SIGNAL_RESULT", "SIGNAL_CANCELLED")


def points(count):
    if not count or count == "no valid count":
        return []
    return [{"label": a, "time": b, "price": float(c)} for a, b, c in PT.findall(count.split(" | ", 2)[2])]


def dump(obj, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, separators=(",", ":"), default=float)


def fingerprint():
    """The engine fingerprint recorded at the freeze (docs/FREEZE.json); tools/check_freeze.py verifies it."""
    p = os.path.join(ROOT, "docs", "FREEZE.json")
    return json.load(open(p, encoding="utf-8"))["fingerprint"] if os.path.exists(p) else None


def main():
    states = json.load(open(os.path.join(OUT, "states.json"), encoding="utf-8"))
    signals = json.load(open(os.path.join(OUT, "signals.json"), encoding="utf-8"))
    labels = json.load(open(os.path.join(OUT, "labels.json"), encoding="utf-8"))
    results = json.load(open(os.path.join(OUT, "results.json"), encoding="utf-8"))
    rows = S.read(os.path.join(ROOT, "log", "events.jsonl"))
    uni = D.universe().set_index("symbol")
    if os.path.isdir(SITE):
        shutil.rmtree(SITE)
    os.makedirs(os.path.join(SITE, "sym"))
    last_upd, by_sf, last_row = {}, {}, {}
    for r in rows:
        k = (r["symbol"], r["frame"])
        if r["kind"] in KEEP:
            by_sf.setdefault(k, []).append(r)
        if r["kind"] in ("STATE", "COUNT_UPDATE", "COUNT_INVALIDATED", "PATTERN_COMPLETE"):
            last_upd[k] = r["issue_time"]
            last_row[k] = r   # the screener state is copied from this sealed row, never derived
    # ---------------- screener
    scr = []
    for s in states:
        k = (s["symbol"], s["frame"])
        act = s.get("active") or []
        a = next((x for x in act if x["state"] == "in trade"), None) or next((x for x in act if x["state"] == "confirmed"), None) \
            or next((x for x in act if x["state"] == "setup"), None)
        close = s["last_close"]
        rr = None
        if a:
            ref = a["entry"] if a["entry"] is not None else (a["trigger"] if a["state"] == "setup" else close)
            risk = abs(ref - a["stop"])
            rr = round(abs(a["t1"] - ref) / risk, 2) if risk > 0 else None
        lr = last_row.get(k)
        state = lr["status"] if lr else "Candidate"
        scr.append({"symbol": s["symbol"], "name": uni.loc[s["symbol"], "name"], "sector": uni.loc[s["symbol"], "sector"],
                    "frame": s["frame"], "degree": s["degree"], "count": s["count"], "pattern": s.get("pattern"),
                    "sub": s.get("sub"), "wave_now": s.get("wave_now"), "status": s["status"], "state": state,
                    "direction": {1: "up", -1: "down"}.get(s["run_dir"], "neutral"), "last_close": close,
                    "last_bar": s["last_bar"], "signal": a, "entry": a["entry"] if a else None,
                    "t1": a["t1"] if a else None, "t2": a["t2"] if a else None, "stop": a["stop"] if a else None,
                    "rr": rr, "invalidation": s.get("inval"), "inval_side": s.get("inval_side"), "confidence": s.get("conf"),
                    "last_update": last_upd.get(k), "log_seq": lr["seq"] if lr else None,
                    "log_kind": lr["kind"] if lr else None, "conflict": s["conflict"],
                    "higher_dir": {1: "up", -1: "down"}.get(s["higher_dir"], None)})
    bad = [x for x in scr if last_row.get((x["symbol"], x["frame"])) and x["state"] != last_row[(x["symbol"], x["frame"])]["status"]]
    assert not bad, f"screener state differs from the sealed log in {len(bad)} rows"
    dump(scr, os.path.join(SITE, "screener.json"))
    dump(signals, os.path.join(SITE, "signals.json"))
    dump(results, os.path.join(SITE, "results.json"))
    # ---------------- per symbol
    frames = {fr: D.load(fr) for fr in D.FRAMES}
    st_by = {(s["symbol"], s["frame"]): s for s in states}
    for sym in uni.index:
        out = {"symbol": sym, "name": uni.loc[sym, "name"], "sector": uni.loc[sym, "sector"], "frames": {}}
        for fr in D.FRAMES:
            df = frames[fr]
            g = df[(df.symbol == sym) & (df.time >= CFG["frames"][fr]["chart_from"])]
            tl = []
            for r in by_sf.get((sym, fr), []):
                x = {"t": r["issue_time"], "bar": r["bar_time"], "kind": r["kind"], "status": r["status"],
                     "reason": r["reason"], "seq": r["seq"]}
                if r["kind"] in ("STATE", "COUNT_UPDATE"):
                    x.update(count=r["count"], points=points(r["count"]), inval=r.get("invalidation"),
                             conf=r.get("conf"), alts=r.get("alts", []))
                for f in ("entry", "stop", "t1", "t2", "exit", "R", "trigger", "price", "label"):
                    if r.get(f) is not None:
                        x[f] = r[f]
                tl.append(x)
            out["frames"][fr] = {
                "degree": CFG["frames"][fr]["degree"],
                "bars": [[t, o, h, l, c] for t, o, h, l, c in zip(g.time, g.open, g.high, g.low, g.close)],
                "state": st_by.get((sym, fr)),
                "labels": [{k: v for k, v in lb.items() if k != "lineage"} for lb in labels.get(f"{sym}|{fr}", [])],
                "signals": [x for x in signals if x["symbol"] == sym and x["frame"] == fr],
                "timeline": tl}
        dump(out, os.path.join(SITE, "sym", sym + ".json"))
    man = json.load(open(os.path.join(ROOT, "snapshot", "manifest.json"), encoding="utf-8"))
    meta = {"generated_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M"),
            "data_last": {fr: str(frames[fr]["time"].max()) for fr in D.FRAMES},
            "snapshot_last": {fr: man["files"][fr + ".parquet"]["last"] for fr in D.FRAMES},
            "log_rows": len(rows), "head_hash": rows[-1]["hash"], "engine_fingerprint": fingerprint(),
            "frames": {fr: {"degree": CFG["frames"][fr]["degree"], "log_from": CFG["frames"][fr]["log_from"],
                            "scored": fr in ("daily", "hourly")} for fr in D.FRAMES},
            "symbols": list(uni.index), "sectors": sorted(set(uni["sector"]))}
    dump(meta, os.path.join(SITE, "meta.json"))
    print("site data:", len(scr), "screener rows,", len(uni), "symbol files")


if __name__ == "__main__":
    main()
