"""One command for everything.

  python run.py engine     run the engine on the whole universe -> log/events.jsonl (sealed), out/*.json
  python run.py report     results report -> docs/RESULTS.md, out/results.json
  python run.py test       repaint cut test + independent rule audit + log chain check
  python run.py site       build the dashboard data -> site/data/
  python run.py all        engine + test + report + site
"""
import json, os, sys, time
import yaml

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from ewc import data as D
from ewc import sealedlog as S
from ewc.engine import FrameRunner

CFG = yaml.safe_load(open(os.path.join(ROOT, "config.yaml"), encoding="utf-8"))
OUT = os.path.join(ROOT, "out")
LOG = os.path.join(ROOT, "log", "events.jsonl")


def run_symbol(sym, frames, cfg=CFG, cut=None):
    """Run W -> D -> H -> 15m for one symbol. cut: {frame: n_bars} keeps only the first n bars (repaint test)."""
    res, higher = {}, None
    daily = frames["daily"][frames["daily"].symbol == sym].reset_index(drop=True)
    for fr in D.FRAMES:
        df = frames[fr][frames[fr].symbol == sym].reset_index(drop=True)
        if cut and fr in cut:
            df = df.iloc[:cut[fr]].reset_index(drop=True)
        if len(df) < 30:
            continue
        r = FrameRunner(sym, fr, df, cfg, higher=higher, daily=daily if fr == "weekly" else None).run()
        res[fr] = r
        higher = tuple(map(list, zip(*r.timeline))) if r.timeline else None
    return res


def sig_rows(r):
    out = []
    for sg in r.signals:
        g = lambda k: r.CT[sg[k]] if sg.get(k) is not None else None
        out.append({"symbol": r.sym, "frame": r.frame, "dir": "up" if sg["d"] == 1 else "down",
                    "setup_time": g("setup_i"), "confirm_time": sg["confirm_time"], "entry_time": g("entry_t"),
                    "entry": sg.get("entry"), "stop": sg["stop"], "t1": sg["t1"], "t2": sg["t2"],
                    "exit_time": g("exit_t"), "exit": sg.get("exit"), "R": sg.get("R"),
                    "outcome": sg.get("outcome"), "count": sg["count"],
                    "in_window": sg["confirm_time"] >= r.log_from})
    return out


def engine():
    t0 = time.time()
    man = D.verify_snapshot()
    frames = {fr: D.load(fr) for fr in D.FRAMES}
    uni = D.universe()
    events, signals, states, labels = [], [], [], {}
    for sym in uni["symbol"]:
        res = run_symbol(sym, frames)
        for fr, r in res.items():
            for n, e in enumerate(r.events):
                e["_n"] = n
                events.append(e)
            signals += sig_rows(r)
            states.append(r.state(CFG["clear_confidence"]))
            labels[f"{sym}|{fr}"] = r.labels
        print(sym, f"{time.time() - t0:.0f}s", flush=True)
    sealed = S.seal(events)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    if os.path.exists(LOG):
        ok, at = S.is_prefix(S.read(LOG), sealed)
        if not ok:
            raise SystemExit(f"REFUSED: the new log does not keep the old log as a prefix (first difference at row {at})")
    S.write(sealed, LOG)
    json.dump(signals, open(os.path.join(OUT, "signals.json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(states, open(os.path.join(OUT, "states.json"), "w", encoding="utf-8"), ensure_ascii=False, default=float)
    json.dump(labels, open(os.path.join(OUT, "labels.json"), "w", encoding="utf-8"), ensure_ascii=False, default=float)
    last = {fr: man["files"][fr + ".parquet"]["last"] for fr in D.FRAMES}
    json.dump({"rows": len(sealed), "head": sealed[-1]["hash"] if sealed else S.GENESIS, "data_last": last,
               "seconds": round(time.time() - t0)}, open(os.path.join(OUT, "engine_meta.json"), "w"), indent=1)
    print(f"done: {len(sealed)} log rows, {len(signals)} signals, {time.time() - t0:.0f}s")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd in ("engine", "all"):
        engine()
    if cmd in ("test", "all"):
        from tests.test_repaint import main as tr
        tr()
    if cmd in ("report", "all"):
        from report.make_report import main as rep
        rep()
    if cmd in ("site", "all"):
        from site_build.build import main as sb
        sb()
