"""Python twin of pine/ewc_wave3.pine (mode A), bar for bar, plus the match check against the engine.

Mode A rules (the Pine edition of the wave-3 signal):
- Pivots: the engine's own causal ATR zigzag (ewc.pivots.ZigZag, same k, same start bar) -> pivots identical to the engine.
- Setup: when a pivot is confirmed and the last three pivots are L,H,L with p2 > p0 and 0.236 <= (p1-p2)/(p1-p0) < 1
  (mirror for down). p0,p1,p2 = waves 0,1,2. One setup per direction; a newer setup replaces an unconfirmed one.
  One signal per (direction, p0 bar).
- Cancel: price touches p2 before confirmation (not on the setup bar itself, as in the engine).
- Confirm: first close beyond p1. Entry: next bar's open (void if that open is already beyond T1 or the stop).
- Exit: stop (gap through it fills at the open; stop first if one bar touches both) or T1 (a gap beyond T1 exits at T1).
Usage: python pine/pine_mirror.py            -> match check (docs in pine/MATCH_CHECK.md)
       python pine/pine_mirror.py AAPL daily -> expected markers for a demo chart
"""
import json, os, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import yaml
from ewc import data as D
from ewc.pivots import ZigZag

CFG = yaml.safe_load(open(os.path.join(ROOT, "config.yaml"), encoding="utf-8"))


def run(df, frame):
    k = CFG["frames"][frame]["k"]
    zz = ZigZag(k, CFG["atr_period"])
    T, O, H, L, C = (df[c].tolist() for c in ("time", "open", "high", "low", "close"))
    CT = D.close_times(df, frame)
    setups, trades, pending, used, sigs = {}, [], [], set(), []
    for t in range(len(T)):
        o, h, l, c = O[t], H[t], L[t], C[t]
        for sg in pending:                                   # entries at this open
            sg["entry"], sg["entry_t"] = o, t
            if sg["d"] * (o - sg["t1"]) >= 0 or sg["d"] * (o - sg["stop"]) <= 0:
                sg["outcome"] = "void"
            else:
                trades.append(sg)
        pending = []
        for sg in list(trades):                              # trade management
            d, e, st, t1 = sg["d"], sg["entry"], sg["stop"], sg["t1"]
            ex = win = None
            if t > sg["entry_t"] and d * (o - st) <= 0:
                ex, win = o, False                           # gap through the stop: fill at the open
            elif t > sg["entry_t"] and d * (o - t1) >= 0:
                ex, win = t1, True                           # gap beyond T1: exit at T1
            elif (l <= st) if d == 1 else (h >= st):
                ex, win = st, False                          # stop first, also when the bar touches T1 too
            elif (h >= t1) if d == 1 else (l <= t1):
                ex, win = t1, True
            if ex is not None:
                sg["exit"], sg["exit_time"], sg["R"] = ex, CT[t], d * (ex - e) / (d * (e - st))
                sg["outcome"] = "win" if win else "loss"
                trades.remove(sg)
        for d, sg in list(setups.items()):                   # stop touched before confirmation
            if t > sg["setup_t"] and ((l <= sg["stop"]) if d == 1 else (h >= sg["stop"])):
                del setups[d]
        p = zz.update(t, h, l, c)
        if p is not None and len(zz.pivots) >= 3:            # new setup from the last three pivots
            p0, p1, p2 = zz.pivots[-3:]
            d = 1 if p2.kind == "L" else -1
            L1 = abs(p1.price - p0.price)
            r = abs(p1.price - p2.price) / L1 if L1 > 0 else 9
            if d * (p2.price - p0.price) > 0 and 0.236 <= r < 1 and (d, p0.i) not in used:
                setups[d] = {"d": d, "p0": p0.i, "trigger": p1.price, "stop": p2.price,
                             "t1": p2.price + d * L1, "t2": p2.price + d * 1.618 * L1, "setup_t": t,
                             "points": [(T[q.i], q.price) for q in (p0, p1, p2)]}
        for d, sg in list(setups.items()):                   # confirmation at this close
            if d * (c - sg["trigger"]) > 0:
                del setups[d]
                used.add((d, sg["p0"]))
                sg.update(confirm_time=CT[t], confirm_bar=T[t], outcome="pending entry", R=None)
                sigs.append(sg)
                pending.append(sg)
    for sg in trades:
        sg["outcome"] = "open"
    return sigs, zz.pivots, T


def match():
    frames = {fr: D.load(fr) for fr in ("daily", "hourly")}
    eng = [s for s in json.load(open(os.path.join(ROOT, "out", "signals.json"), encoding="utf-8")) if s["in_window"]]
    res = {}
    for fr, df in frames.items():
        lf = CFG["frames"][fr]["log_from"]
        mine = []
        for sym, g in df.groupby("symbol"):
            s, _, _ = run(g.reset_index(drop=True), fr)
            mine += [dict(x, symbol=sym) for x in s if x["confirm_time"] >= lf]
        key = lambda x: (x["symbol"], x["confirm_time"], "up" if x["d"] == 1 else "down") if "d" in x else (x["symbol"], x["confirm_time"], x["dir"])
        Em = {key(x): x for x in eng if x["frame"] == fr}
        Pm = {key(x): x for x in mine}
        E, P = set(Em), set(Pm)
        both = E & P
        r4 = lambda v: None if v is None else round(float(v), 4)
        lev = [k for k in both if all(r4(Em[k][f]) == r4(Pm[k][f]) for f in ("stop", "t1", "t2"))]
        full = [k for k in lev if Em[k]["outcome"] == Pm[k]["outcome"]
                and (Em[k].get("R") is None) == (Pm[k].get("R") is None)
                and (Em[k].get("R") is None or abs(Em[k]["R"] - Pm[k]["R"]) < 1e-6)]
        diff = sorted(set(both) - set(full))[:10]
        done = [x for x in mine if x.get("R") is not None]
        res[fr] = {"engine_signals": len(E), "pine_signals": len(P), "same_bar_same_side": len(both),
                   "engine_found_by_pine_pct": round(100 * len(both) / len(E), 1) if E else None,
                   "pine_found_by_engine_pct": round(100 * len(both) / len(P), 1) if P else None,
                   "same_levels": len(lev), "full_match": len(full),
                   "full_match_pct_of_engine": round(100 * len(full) / len(E), 1) if E else None,
                   "not_full_examples": [list(k) + [Em[k]["outcome"], Em[k].get("R"), Pm[k]["outcome"], Pm[k].get("R")] for k in diff],
                   "engine_only": sorted(E - P)[:10],
                   "pine_closed": len(done), "pine_t1_hit_pct": round(100 * sum(x["outcome"] == "win" for x in done) / len(done), 1) if done else None,
                   "pine_mean_R": round(sum(x["R"] for x in done) / len(done), 3) if done else None,
                   "pine_outcomes": dict(Counter(x["outcome"] for x in mine))}
    json.dump(res, open(os.path.join(ROOT, "out", "pine_match.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))


def demo(sym, fr):
    df = D.load(fr)
    g = df[df.symbol == sym].reset_index(drop=True)
    sigs, piv, T = run(g, fr)
    lf = CFG["frames"][fr]["log_from"]
    print(f"Expected on {sym} {fr} (mode A, from {lf}):")
    for s in sigs:
        if s["confirm_time"] >= lf:
            print(f"  {'UP  ' if s['d'] == 1 else 'DOWN'} confirm {s['confirm_bar']}  entry {s.get('entry')}  stop {s['stop']}  "
                  f"T1 {round(s['t1'], 4)}  -> {s['outcome']}  R {None if s.get('R') is None else round(s['R'], 3)}")
    print("Last 8 pivots:", " ".join(f"{p.kind}:{T[p.i]}@{p.price}" for p in piv[-8:]))


if __name__ == "__main__":
    if len(sys.argv) >= 3:
        demo(sys.argv[1], sys.argv[2])
    else:
        match()
