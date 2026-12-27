"""Point-in-time tests.

1) Cut test: cut ALL frames of a symbol at time T (bars complete by T only), run, then run again with the data cut
   5, 10, 50 and 100 bars of the tested frame later. Every event issued at or before T must be identical in all runs
   and identical to the full run.
2) Independent rule audit: re-parse every count written in the sealed log and re-check the strict rules from prices.
3) Hash-chain check of the sealed log.
"""
import json, math, os, random, re, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import run as R
from ewc import data as D
from ewc import sealedlog as S

EXTRA = [0, 5, 10, 50, 100]
PT = re.compile(r"(\S+?):(\d{4}-\d{2}-\d{2}(?: \d{2}:\d{2})?)@([\d.]+)")


def strip(e):
    return json.dumps({k: v for k, v in e.items() if k != "_n"}, sort_keys=True, default=float)


def events_upto(res, T):
    return [strip(e) for fr in D.FRAMES if fr in res for e in res[fr].events if e["issue_time"] <= T]


def cut_counts(frames, sym, T):
    out = {}
    for fr in D.FRAMES:
        df = frames[fr][frames[fr].symbol == sym].reset_index(drop=True)
        ct = D.close_times(df, fr, frames["daily"][frames["daily"].symbol == sym] if fr == "weekly" else None)
        out[fr] = sum(1 for x in ct if x <= T)
    return out


def cut_test(n_sym=8, cuts_per=2, seed=7):
    frames = {fr: D.load(fr) for fr in D.FRAMES}
    syms = sorted(D.universe()["symbol"])
    rnd = random.Random(seed)
    pick = rnd.sample(syms, n_sym)
    rows, fails = [], 0
    for sym in pick:
        full = R.run_symbol(sym, frames)
        for fr in ("weekly", "daily", "hourly"):
            r = full[fr]
            lo = next(i for i, x in enumerate(r.CT) if x >= r.log_from)
            for _ in range(cuts_per):
                i = rnd.randrange(lo, len(r.CT) - 101)
                T = r.CT[i]
                ref = events_upto(full, T)
                ok = True
                for ex in EXTRA:
                    res = R.run_symbol(sym, frames, cut=cut_counts(frames, sym, r.CT[i + ex]))
                    if events_upto(res, T) != ref:
                        ok = False
                rows.append({"symbol": sym, "frame": fr, "cut_time": T, "events_before_cut": len(ref), "identical": ok})
                fails += (not ok)
                print(sym, fr, T, len(ref), "OK" if ok else "DIFF", flush=True)
    return rows, fails


def f(price, d, log):
    return d * (math.log(price) if log else price)


def audit(rows):
    deg = {"weekly": r"^[①②③④⑤ⒶⒷⒸⒹⒺⓌⓍⓎⓏ]$", "daily": r"^\([1-5A-EWXYZ]\)$", "hourly": r"^[1-5A-EWXYZ]$",
           "m15": r"^(i|ii|iii|iv|v|[a-ewxyz])$"}
    bad, checked = [], 0
    for r in rows:
        cnt = r.get("count") or ""
        if r["kind"] not in ("STATE", "COUNT_UPDATE") or cnt == "no valid count":
            continue
        head, state, pts = cnt.split(" | ", 2)
        code = head.split()[0]
        pat, d = code[:-1], (1 if code[-1] == "+" else -1)
        P = PT.findall(pts)
        labels, prices = [p[0] for p in P], [float(p[2]) for p in P]
        log = r["frame"] == "weekly"
        v = [f(x, d, log) for x in prices]
        m = len(v) - 1
        L = [None] + [abs(v[k] - v[k - 1]) for k in range(1, m + 1)]
        errs = []
        for k in range(1, m + 1):  # legs alternate: odd legs up in f, even legs down
            if (v[k] - v[k - 1]) * (1 if k % 2 else -1) <= 0:
                errs.append(f"leg {k} wrong direction")
        maxlegs = {"IMP": 5, "DIAG": 5, "ZZ": 3, "FLAT": 3, "WXY": 3, "TRI": 5, "WXYXZ": 5}[pat]
        if m > maxlegs:
            errs.append("too many legs")
        if pat in ("IMP", "DIAG"):
            if m >= 2 and not v[2] > v[0]:
                errs.append("wave 2 beyond the start of wave 1")
            if m >= 5 and L[3] < L[1] and L[3] < L[5]:
                errs.append("wave 3 is the shortest")
            if pat == "IMP" and m >= 4 and not v[4] > v[1]:
                errs.append("wave 4 overlaps wave 1 (not a diagonal)")
        if pat == "ZZ" and m >= 2 and not L[2] < L[1]:
            errs.append("zigzag B beyond A start")
        if any(not re.match(deg[r["frame"]], x) for x in labels[1:]):
            errs.append("degree notation does not match the frame")
        checked += 1
        if errs:
            bad.append({"seq": r["seq"], "symbol": r["symbol"], "frame": r["frame"], "count": cnt, "errors": errs})
    return checked, bad


def main():
    t0 = time.time()
    rows = S.read(R.LOG)
    ok, n = S.verify(rows)
    checked, bad = audit(rows)
    cut_rows, fails = cut_test()
    res = {"chain_ok": ok, "chain_rows": n, "counts_audited": checked, "rule_violations": len(bad),
           "violations": bad[:50], "cut_series": len(cut_rows), "cut_failures": fails, "cut_rows": cut_rows,
           "extra_bars": EXTRA, "seconds": round(time.time() - t0)}
    json.dump(res, open(os.path.join(R.OUT, "tests.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"chain ok={ok} rows={n} | counts audited={checked} violations={len(bad)} | "
          f"cut series={len(cut_rows)} failures={fails} | {res['seconds']}s")


if __name__ == "__main__":
    main()
