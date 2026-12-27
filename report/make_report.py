"""Results computed from the sealed log only (what a judge can recompute), plus the test file.
Writes out/results.json and docs/RESULTS_NUMBERS.md (tables, Arabic + English headers)."""
import json, os, sys
from bisect import bisect_right
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from ewc import data as D
from ewc import sealedlog as S
import yaml

CFG = yaml.safe_load(open(os.path.join(ROOT, "config.yaml"), encoding="utf-8"))
OUT = os.path.join(ROOT, "out")
MIN_COV = {"daily": 60, "hourly": 50}
MIN_SIG = 20


def coverage(rows, frames):
    """Share of (symbol, bar) points in the frame's window at which a valid primary count stood, read from the log."""
    tl = defaultdict(list)  # (sym, frame) -> [(issue_time, valid)]
    for r in rows:
        if r["kind"] in ("STATE", "COUNT_UPDATE"):
            tl[(r["symbol"], r["frame"])].append((r["issue_time"], r["count"] != "no valid count"))
        elif r["kind"] == "COUNT_INVALIDATED":
            tl[(r["symbol"], r["frame"])].append((r["issue_time"], False))
    out = {}
    for fr in D.FRAMES:
        df = frames[fr]
        lf = CFG["frames"][fr]["log_from"]
        tot = ok = 0
        end_ok = end_n = 0
        for sym, g in df.groupby("symbol"):
            g = g.reset_index(drop=True)
            ct = [x for x in D.close_times(g, fr, frames["daily"][frames["daily"].symbol == sym] if fr == "weekly" else None) if x >= lf]
            ev = tl.get((sym, fr), [])
            # last state per issue time (rows at one time are in log order: invalidation then the new count)
            times = [e[0] for e in ev]
            for x in ct:
                j = bisect_right(times, x) - 1
                tot += 1
                ok += 1 if j >= 0 and ev[j][1] else 0
            if ct:
                j = bisect_right(times, ct[-1]) - 1
                end_n += 1
                end_ok += 1 if j >= 0 and ev[j][1] else 0
        out[fr] = {"bars": tot, "valid_pct": round(100 * ok / tot, 1) if tot else None,
                   "symbols_end": end_n, "valid_end_pct": round(100 * end_ok / end_n, 1) if end_n else None}
    return out


def signals_from_log(rows):
    sig = {}
    for r in rows:
        k = (r["symbol"], r["frame"], r["bar_time"])
        if r["kind"] == "SIGNAL_CONFIRMED":
            sig[k] = {"symbol": r["symbol"], "frame": r["frame"], "confirm_time": r["issue_time"],
                      "dir": "up" if r["t1"] > r["stop"] else "down", "stop": r["stop"], "t1": r["t1"], "t2": r["t2"],
                      "trigger": r.get("trigger"), "count": r["count"], "outcome": "pending entry", "R": None}
        elif k in sig and r["kind"] == "SIGNAL_ENTRY":
            sig[k].update(entry=r["entry"], entry_time=r["issue_time"], outcome="open")
        elif k in sig and r["kind"] == "SIGNAL_VOID":
            sig[k].update(entry=r["entry"], entry_time=r["issue_time"], outcome="void")
        elif k in sig and r["kind"] == "SIGNAL_RESULT":
            sig[k].update(exit=r["exit"], exit_time=r["issue_time"], R=r["R"], why=r["reason"],
                          outcome="win" if r["reason"].startswith("T1") else "loss")
    return list(sig.values())


def metrics(xs):
    done = sorted([x for x in xs if x["R"] is not None], key=lambda x: x["exit_time"])
    cum = mx = dd = 0.0
    for x in done:
        cum += x["R"]
        mx = max(mx, cum)
        dd = max(dd, mx - cum)
    n = len(done)
    oc = defaultdict(int)
    for x in xs:
        oc[x["outcome"]] += 1
    return {"signals": len(xs), "closed": n, "wins": oc["win"], "losses": oc["loss"], "void": oc["void"],
            "open": oc["open"] + oc["pending entry"],
            "t1_hit_pct": round(100 * oc["win"] / n, 1) if n else None,
            "mean_R": round(sum(x["R"] for x in done) / n, 3) if n else None,
            "total_R": round(cum, 2), "max_dd_R": round(dd, 2)}


def gap_view(xs):
    """The judge's ruling (2026-12-27): an entry open already beyond T1 counts as T1 hit, +1R. Shown next to the
    result without those gap hits, so the share of the net that comes from gaps is visible (Addendum H)."""
    ys, gaps = [], 0
    for x in xs:
        y = dict(x)
        d = 1 if x["dir"] == "up" else -1
        if x["outcome"] == "void" and x.get("entry") is not None and d * (x["entry"] - x["t1"]) >= 0:
            y.update(outcome="win", R=1.0, exit_time=x.get("entry_time") or x["confirm_time"])
            gaps += 1
        ys.append(y)
    m = metrics(ys)
    rest = [y for y, x in zip(ys, xs) if x["R"] is not None]
    mr = metrics(rest)
    net, net_gap = m["total_R"], float(gaps)
    return {"judge_rule": m, "gap_hits": gaps, "net_R_from_gaps": net_gap, "net_R_rest": round(net - net_gap, 2),
            "mean_R_rest": mr["mean_R"], "hit_pct_rest": mr["t1_hit_pct"], "max_dd_R_rest": mr["max_dd_R"],
            "gap_share_of_net_pct": round(100 * net_gap / net, 1) if net else None}


def main():
    rows = S.read(os.path.join(ROOT, "log", "events.jsonl"))
    ok, n = S.verify(rows)
    frames = {fr: D.load(fr) for fr in D.FRAMES}
    cov = coverage(rows, frames)
    sigs = signals_from_log(rows)
    eng = json.load(open(os.path.join(OUT, "signals.json"), encoding="utf-8"))
    eng_in = [s for s in eng if s["in_window"]]
    res = {"log_rows": n, "chain_ok": ok, "head_hash": rows[-1]["hash"], "coverage": coverage and cov,
           "signals": {}, "by_year": {}, "cross_check": {"log_signals": len(sigs), "engine_signals_in_window": len(eng_in)}}
    for fr in ("daily", "hourly", "weekly", "m15"):
        xs = [s for s in sigs if s["frame"] == fr]
        res["signals"][fr] = {"all": metrics(xs), "up": metrics([s for s in xs if s["dir"] == "up"]),
                              "down": metrics([s for s in xs if s["dir"] == "down"])}
        yrs = sorted({s["confirm_time"][:4] for s in xs})
        res.setdefault("gap_view", {})[fr] = gap_view(xs)
        res["by_year"][fr] = {y: metrics([s for s in xs if s["confirm_time"][:4] == y]) for y in yrs}
    st = json.load(open(os.path.join(OUT, "states.json"), encoding="utf-8"))
    res["conflicts_end"] = {fr: sum(1 for s in st if s["frame"] == fr and s["conflict"]) for fr in D.FRAMES}
    res["symbols"] = len({s["symbol"] for s in st})
    res["gates"] = {fr: {"coverage_ok": cov[fr]["valid_pct"] >= MIN_COV[fr],
                         "signals_ok": res["signals"][fr]["all"]["signals"] >= MIN_SIG} for fr in MIN_COV}
    tp = os.path.join(OUT, "tests.json")
    if os.path.exists(tp):
        t = json.load(open(tp, encoding="utf-8"))
        res["tests"] = {k: t.get(k) for k in ("chain_ok", "counts_audited", "rule_violations", "cut_series", "cut_failures",
                                               "extra_bars", "points_with_two_labels", "relabels_without_event")}
    json.dump(res, open(os.path.join(OUT, "results.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    write_md(res)
    print(json.dumps({"coverage": cov, "gates": res["gates"], "cross": res["cross_check"]}, ensure_ascii=False))


def write_md(res):
    L = ["# الأرقام — Results numbers", "",
         f"السجل المختوم / sealed log: {res['log_rows']:,} صف/rows — سلسلة التجزئة سليمة / chain OK: {res['chain_ok']}",
         f"آخر بصمة / head hash: `{res['head_hash']}`", "",
         "## التغطية (عدّ أولي صالح) — Coverage (valid primary count)", "",
         "| الفريم Frame | نقاط القياس Bars×symbols | تغطية عبر الزمن Over time % | في آخر شمعة At last bar % | الحد Minimum |",
         "|---|---|---|---|---|"]
    for fr in D.FRAMES:
        c = res["coverage"][fr]
        L.append(f"| {fr} | {c['bars']:,} | {c['valid_pct']} | {c['valid_end_pct']} | {MIN_COV.get(fr, '—')} |")
    L += ["", "## إشارات الموجة 3 — Wave-3 signals (in window / داخل النافذة)", "",
          "| الفريم Frame | الاتجاه Side | إشارات Signals | مغلقة Closed | ربح T1 Wins | خسارة Losses | ملغاة Void | مفتوحة Open | إصابة T1 % | متوسط R | مجموع R | أقصى تراجع Max DD (R) |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for fr in ("daily", "hourly", "weekly", "m15"):
        for side in ("up", "down", "all"):
            m = res["signals"][fr][side]
            L.append(f"| {fr} | {side} | {m['signals']} | {m['closed']} | {m['wins']} | {m['losses']} | {m['void']} | {m['open']} | "
                     f"{m['t1_hit_pct']} | {m['mean_R']} | {m['total_R']} | {m['max_dd_R']} |")
    L += ["", "weekly: للعرض فقط، لا يُقاس / display only, not scored. m15: يُقاس على النافذة الحية فقط / scored on the live window only.",
          "", "## حسب السنة — By year", "", "| الفريم Frame | السنة Year | إشارات | مغلقة | إصابة T1 % | متوسط R | أقصى تراجع (R) |", "|---|---|---|---|---|---|---|"]
    for fr in ("daily", "hourly"):
        for y, m in res["by_year"][fr].items():
            L.append(f"| {fr} | {y} | {m['signals']} | {m['closed']} | {m['t1_hit_pct']} | {m['mean_R']} | {m['max_dd_R']} |")
    L += ["", "## اعتماد الصافي على الفجوات — Gap dependence (judge's +1R ruling)", "",
          "حكم الحكم: افتتاح شمعة الدخول بعد T1 = إصابة +1R. الجدول يعرض الصافي بالحكم ثم بدون إصابات الفجوة.",
          "Judge's ruling: an entry open already beyond T1 = T1 hit, +1R. Net with the ruling, then without those gap hits.", "",
          "| الفريم Frame | إصابة % (حكم) | متوسط R (حكم) | صافي R (حكم) | فجوات Gap hits | صافي من الفجوات | صافي بقية الصفقات | متوسط R بدون فجوات | إصابة % بدون فجوات | حصة الفجوات من الصافي % |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for fr in ("daily", "hourly"):
        g = res["gap_view"][fr]; m = g["judge_rule"]
        L.append(f"| {fr} | {m['t1_hit_pct']} | {m['mean_R']} | {m['total_R']} | {g['gap_hits']} | {g['net_R_from_gaps']} | "
                 f"{g['net_R_rest']} | {g['mean_R_rest']} | {g['hit_pct_rest']} | {g['gap_share_of_net_pct']} |")
    t = res.get("tests", {})
    L += ["", "## الاختبارات — Tests", "",
          f"- عدّات مُراجعة بشكل مستقل / counts audited independently: {t.get('counts_audited')} — مخالفات القواعد الصارمة / strict-rule violations: {t.get('rule_violations')}",
          f"- نقاط مؤكدة غيّرت تسميتها دون حدث صريح / confirmed points relabelled without an explicit event: {t.get('relabels_without_event')} (نقاط بتسميتين بعد حدث صريح / points with two labels after an explicit event: {t.get('points_with_two_labels')})",
          f"- اختبار القطع / cut test: {t.get('cut_series')} سلسلة/series × إعادة تشغيل/reruns at +{t.get('extra_bars')} — اختلافات / differences: {t.get('cut_failures')}",
          f"- تعارضات بين الفريمات في آخر شمعة / top-down conflicts at the last bar: {res['conflicts_end']} (من / of {res['symbols']})",
          f"- مراجعة متقاطعة / cross-check: إشارات من السجل {res['cross_check']['log_signals']} مقابل إشارات المحرك داخل النافذة {res['cross_check']['engine_signals_in_window']}",
          "", "## بوابات الحد الأدنى — Minimum gates", ""]
    for fr, g in res["gates"].items():
        L.append(f"- {fr}: تغطية/coverage {'✔' if g['coverage_ok'] else '✘'} — 20 إشارة/signals {'✔' if g['signals_ok'] else '✘'}")
    open(os.path.join(ROOT, "docs", "RESULTS_NUMBERS.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
