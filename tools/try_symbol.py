"""Quick look at one symbol: python tools/try_symbol.py SPY"""
import sys, time, yaml
from collections import Counter as C
sys.path.insert(0, ".")
from ewc import data as D
from ewc.engine import FrameRunner
cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
syms = sys.argv[1:] or ["SPY"]
dd, wk, hr = D.load("daily"), D.load("weekly"), D.load("hourly")
for sym in syms:
    t0 = time.time()
    w = FrameRunner(sym, "weekly", wk[wk.symbol == sym].reset_index(drop=True), cfg, daily=dd[dd.symbol == sym]).run()
    d = FrameRunner(sym, "daily", dd[dd.symbol == sym].reset_index(drop=True), cfg, higher=tuple(map(list, zip(*w.timeline)))).run()
    h = FrameRunner(sym, "hourly", hr[hr.symbol == sym].reset_index(drop=True), cfg, higher=tuple(map(list, zip(*d.timeline)))).run()
    print(f"== {sym} ({time.time()-t0:.1f}s)")
    for r in (w, d, h):
        s = r.state(cfg["clear_confidence"])
        print(f" {r.frame:7s} {s['status']:8s} conf {s.get('conf')} | {s['count']} | inval {s.get('inval')} | conflict {s['conflict']}")
        for a in s.get("alts", []):
            print(f"    alt {a['conf']} {a['count'][:110]}")
        sig = [x for x in r.signals if x["confirm_time"] >= r.log_from]
        rs = [x["R"] for x in sig if x.get("R") is not None]
        print(f"    events {len(r.events)} | labels {len(r.labels)} | signals {len(sig)} {dict(C(x.get('outcome') for x in sig))}"
              f" meanR {round(sum(rs)/len(rs), 3) if rs else None}")
