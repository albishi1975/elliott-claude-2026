"""Bar-by-bar runner for one symbol and one frame. What is said at bar t uses bars 0..t only.

Order inside bar t: (1) fill entries confirmed at t-1 on this open, (2) manage open trades with this bar,
(3) cancel setups whose stop traded, (4) invalidation / completion of the primary count from this bar's range,
(5) pivots at this close, (6) recount on a new pivot or after an invalidation, (7) wave-3 setups and triggers at this close.
"""
import math
from bisect import bisect_right
from .pivots import ZigZag
from .counting import Counter, FAMILY, SHORT
from . import data as D

CIRC = "①②③④⑤"
ROMAN = ["i", "ii", "iii", "iv", "v"]


def fmt(x):
    return ("%.4f" % x).rstrip("0").rstrip(".")


def deg_label(raw, degree):
    if raw == "0":
        return "0"
    if degree == "Primary":
        return CIRC[int(raw) - 1] if raw.isdigit() else chr(0x24B6 + ord(raw) - 65)
    if degree == "Intermediate":
        return "(" + raw + ")"
    if degree == "Minute":
        return ROMAN[int(raw) - 1] if raw.isdigit() else raw.lower()
    return raw


def leg_dir(c, k):
    return c.d if k % 2 == 1 else -c.d


def run_dir(c):
    """Price direction of the leg the count is in now (after a complete pattern: the next leg)."""
    if c is None:
        return 0
    return -leg_dir(c, c.m) if c.complete else leg_dir(c, c.m + 1)


def net_dir(c):
    return 0 if c is None or c.pattern == "triangle" else c.d


class FrameRunner:
    def __init__(self, sym, frame, df, cfg, higher=None, daily=None):
        self.sym, self.frame, self.cfg = sym, frame, cfg
        self.fc = cfg["frames"][frame]
        self.degree = self.fc["degree"]
        self.T = df["time"].tolist()
        self.CT = D.close_times(df, frame, daily)
        self.ST = D.start_times(df, frame)
        self.O, self.H = df["open"].tolist(), df["high"].tolist()
        self.L, self.C = df["low"].tolist(), df["close"].tolist()
        self.higher = higher
        self.counter = Counter(cfg, self.fc)
        self.events, self.signals, self.labels, self.timeline = [], [], [], []
        self.log_from = self.fc["log_from"]
        self.conf_pts = {}   # (bar index, price) -> confirmed label, since the last explicit event (Addendum H)

    # ------------------------------------------------------------------ helpers
    def describe(self, c):
        if c is None:
            return "no valid count"
        pts = " ".join(f"{deg_label('0' if k == 0 else c.label(k), self.degree)}:{self.T[p.i]}@{fmt(p.price)}"
                       for k, p in enumerate(c.pts))
        state = "complete" if c.complete else "in " + deg_label(c.wave_now(), self.degree)
        sub = (" " + c.sub) if c.sub else ""
        return f"{SHORT[c.pattern]}{'+' if c.d == 1 else '-'}{sub} | {state} | {pts}"

    def emit(self, t, kind, status, reason, bar_i=None, **kw):
        if kind in ("COUNT_INVALIDATED", "PATTERN_COMPLETE"):
            self.conf_pts.clear()
        if self.CT[t] < self.log_from:
            return
        row = {"symbol": self.sym, "frame": self.frame, "bar_time": self.T[bar_i if bar_i is not None else t],
               "issue_time": self.CT[t], "kind": kind, "status": status, "reason": reason,
               "count": self.describe(self.best), "entry": None, "stop": None, "t1": None, "t2": None,
               "invalidation": None}
        if self.best is not None and kind in ("STATE", "COUNT_UPDATE"):
            row["invalidation"] = self.best.inval if not self.best.complete else None
            row["conf"] = self.best.conf
            row["alts"] = [f"{self.describe(a)} | conf {a.conf} | inval {None if a.complete else a.inval}" for a in self.alts]
        row.update(kw)
        self.events.append(row)

    def hdir(self, t):
        if not self.higher:
            return 0
        cts, dirs = self.higher
        j = bisect_right(cts, self.ST[t]) - 1
        return dirs[j] if j >= 0 else 0

    def adj(self, c, hd):
        return c.score + (0.10 if hd and net_dir(c) == hd else 0.0)

    def cons(self, c, hd):
        return 1 if (not hd or net_dir(c) in (0, hd)) else 0

    # ------------------------------------------------------------------ main loop
    def run(self):
        cfg = self.cfg
        k = self.fc["k"]
        zz = ZigZag(k, cfg["atr_period"])
        zf = ZigZag(k * cfg["fine_ratio"], cfg["atr_period"])
        self.best, self.alts = None, []
        completed, lock, need, started = False, None, False, False
        fixed, setups, done_keys, trades, pending = set(), {}, set(), [], []
        self.last_invalid_t = None
        self.force, prev_hd = False, 0
        for t in range(len(self.T)):
            o, h, l, c = self.O[t], self.H[t], self.L[t], self.C[t]
            hd = self.hdir(t)
            if hd != prev_hd:
                if hd and self.best is not None and not self.cons(self.best, hd) and not completed:
                    self.force, need = True, True
                prev_hd = hd
            if not started and self.CT[t] >= self.log_from:
                started = True
                self.emit(t, "STATE", "Candidate" if self.best else "Invalidated", "state at the start of the log")
            # (1) entries
            for sg in pending:
                sg["entry_t"], sg["entry"] = t, o
                d = sg["d"]
                if d * (o - sg["t1"]) >= 0 or d * (o - sg["stop"]) <= 0:
                    sg["outcome"], sg["R"] = "void", None
                    self.emit(t, "SIGNAL_VOID", "Invalidated", "entry open already beyond T1 or stop", sg["conf_i"],
                              entry=o, stop=sg["stop"], t1=sg["t1"], t2=sg["t2"], invalidation=sg["stop"])
                else:
                    trades.append(sg)
                    self.emit(t, "SIGNAL_ENTRY", "Confirmed", "entry at the open after the confirmation close",
                              sg["conf_i"], entry=o, stop=sg["stop"], t1=sg["t1"], t2=sg["t2"],
                              invalidation=sg["stop"])
            pending = []
            # (2) trades
            for sg in list(trades):
                d, e, st, t1 = sg["d"], sg["entry"], sg["stop"], sg["t1"]
                risk = d * (e - st)
                ex = None
                if t > sg["entry_t"] and d * (o - st) <= 0:
                    ex, why = o, "gap through the stop"
                elif t > sg["entry_t"] and d * (o - t1) >= 0:
                    ex, why = t1, "T1 (gap)"
                else:
                    hit_s = (l <= st) if d == 1 else (h >= st)
                    hit_t = (h >= t1) if d == 1 else (l <= t1)
                    if hit_s:
                        ex, why = st, "stop" + (" (same bar as T1)" if hit_t else "")
                    elif hit_t:
                        ex, why = t1, "T1"
                if ex is not None:
                    sg["exit_t"], sg["exit"], sg["R"] = t, ex, d * (ex - e) / risk
                    sg["outcome"] = "win" if why.startswith("T1") else "loss"
                    trades.remove(sg)
                    self.emit(t, "SIGNAL_RESULT", "Confirmed", why, sg["conf_i"], entry=e, stop=st, t1=t1,
                              t2=sg["t2"], invalidation=st, exit=ex, R=round(sg["R"], 4))
            # (3) setups whose stop traded before confirmation
            for key, sg in list(setups.items()):
                if (l <= sg["stop"]) if sg["d"] == 1 else (h >= sg["stop"]):
                    del setups[key]
                    self.emit(t, "SIGNAL_CANCELLED", "Invalidated", "wave 2 end traded before confirmation",
                              sg["setup_i"], stop=sg["stop"], t1=sg["t1"], t2=sg["t2"], invalidation=sg["stop"])
            # (4) invalidation / completion of the primary count
            b = self.best
            if b is not None and not b.complete:
                br = None
                if b.inval is not None:
                    if (b.inval_side == "below" and l < b.inval) or (b.inval_side == "above" and h > b.inval):
                        br = f"price traded beyond the invalidation level {b.inval:.2f}"
                if b.limit is not None and ((b.limit_side == "above" and h > b.limit) or
                                            (b.limit_side == "below" and l < b.limit)):
                    br = f"wave 5 passed {b.limit:.2f}: wave 3 would be the shortest"
                if br:
                    self.emit(t, "COUNT_INVALIDATED", "Invalidated", br, invalidation=b.inval)
                    self._mark_lineage(b, "invalidated", t)
                    self.best, self.alts, need, self.last_invalid_t = None, [], True, t
            elif b is not None and b.complete and not completed:
                lvl, sl = b.pts[-2].price, leg_dir(b, b.m)
                if (sl == 1 and l < lvl) or (sl == -1 and h > lvl):
                    completed, lock = True, (b.pts[-1], -sl)
                    self._fix(b, b.m, t, fixed)
                    self.emit(t, "PATTERN_COMPLETE", "Confirmed",
                              f"price crossed {lvl:.2f}, the start of the last leg")
            # (5) pivots
            newp = zz.update(t, h, l, c)
            zf.update(t, h, l, c)
            # (5b) completion by a confirmed counter-move of >= 0.382 x the last leg (Addendum C)
            b = self.best
            if newp is not None and b is not None and b.complete and not completed and newp.i > b.pts[-1].i:
                sl = leg_dir(b, b.m)
                last_len = abs(b.pts[-1].price - b.pts[-2].price)
                if newp.kind != b.pts[-1].kind and sl * (b.pts[-1].price - newp.price) >= 0.382 * last_len:
                    completed, lock = True, (b.pts[-1], -sl)
                    self._fix(b, b.m, t, fixed)
                    self.emit(t, "PATTERN_COMPLETE", "Confirmed", "confirmed counter-move of at least 38.2% of the last leg")
            # (6) recount
            if newp is not None or need:
                need = False
                completed, lock = self._recount(t, zz, zf, hd, completed, lock, fixed)
            # (7) wave-3 setups and triggers
            b = self.best
            for key, sg in list(setups.items()):
                ok = (b is not None and FAMILY[b.pattern] == "M" and b.d == sg["d"] and len(b.pts) >= 3
                      and all(b.pts[j] is sg["pts"][j] for j in range(3)))
                if not ok or b.m >= 3:
                    del setups[key]
                    self.emit(t, "SIGNAL_CANCELLED", "Invalidated",
                              "count changed" if not ok else "wave 3 ended without a close beyond wave 1",
                              sg["setup_i"], stop=sg["stop"], t1=sg["t1"], t2=sg["t2"], invalidation=sg["stop"])
            P3 = zz.pivots[-3:]
            if newp is not None and len(P3) == 3:
                # Addendum H: same replacement rule as the Pine edition: a newer valid 0-1-2 of the same direction
                # (last three confirmed pivots) replaces an unconfirmed setup of that direction.
                q0, q1, q2 = P3
                dq = 1 if q2.kind == "L" else -1
                Lq = abs(q1.price - q0.price)
                rq = abs(q1.price - q2.price) / Lq if Lq > 0 else 9.0
                if dq * (q2.price - q0.price) > 0 and 0.236 <= rq < 1:
                    for key, sg in list(setups.items()):
                        if sg["d"] == dq and not (sg["pts"][0].i == q0.i and sg["pts"][2].i == q2.i):
                            del setups[key]
                            self.emit(t, "SIGNAL_CANCELLED", "Invalidated", "replaced by a newer wave 0-1-2 of the same direction",
                                      sg["setup_i"], stop=sg["stop"], t1=sg["t1"], t2=sg["t2"], invalidation=sg["stop"])
            if (b is not None and FAMILY[b.pattern] == "M" and b.m == 2 and not b.complete and newp is not None
                    and len(P3) == 3 and all(b.pts[j].i == P3[j].i and b.pts[j].price == P3[j].price for j in range(3))):
                key = (b.d, b.pts[0].i)
                p0, p1, p2 = b.pts[:3]
                L1 = abs(p1.price - p0.price)
                rt = abs(p1.price - p2.price) / L1 if L1 > 0 else 9.0
                if key not in done_keys and key not in setups and 0.236 <= rt < 1:
                    sg = {"d": b.d, "pts": (p0, p1, p2), "trigger": p1.price, "stop": p2.price,
                          "t1": p2.price + b.d * cfg["signal"]["t1"] * L1,
                          "t2": p2.price + b.d * cfg["signal"]["t2"] * L1, "setup_i": t,
                          "count": self.describe(b), "symbol": self.sym, "frame": self.frame}
                    setups[key] = sg
                    self.emit(t, "SIGNAL_SETUP", "Candidate", "waves 1 and 2 labelled; waiting for a close beyond wave 1",
                              entry=None, stop=sg["stop"], t1=sg["t1"], t2=sg["t2"], invalidation=sg["stop"],
                              trigger=sg["trigger"])
            for key, sg in list(setups.items()):
                if sg["d"] * (c - sg["trigger"]) > 0:
                    del setups[key]
                    done_keys.add(key)
                    sg["conf_i"] = t
                    sg["confirm_time"] = self.CT[t]
                    self.signals.append(sg)
                    pending.append(sg)
                    self.emit(t, "SIGNAL_CONFIRMED", "Confirmed", "close beyond the end of wave 1",
                              stop=sg["stop"], t1=sg["t1"], t2=sg["t2"], invalidation=sg["stop"],
                              trigger=sg["trigger"])
            self.timeline.append((self.CT[t], run_dir(self.best)))
        for sg in pending:
            sg["outcome"] = "pending entry"
        for sg in trades:
            sg["outcome"] = "open"
        act = lambda sg, st: {"state": st, "dir": "up" if sg["d"] == 1 else "down", "trigger": sg["trigger"],
                              "entry": sg.get("entry"), "stop": sg["stop"], "t1": sg["t1"], "t2": sg["t2"],
                              "since": self.CT[sg.get("entry_t", sg.get("conf_i", sg["setup_i"]))]}
        self.active = ([act(sg, "setup") for sg in setups.values()] + [act(sg, "confirmed") for sg in pending]
                       + [act(sg, "in trade") for sg in trades])
        self.final_hd = self.hdir(len(self.T) - 1) if self.T else 0
        return self

    # ------------------------------------------------------------------ recount
    def _recount(self, t, zz, zf, hd, completed, lock, fixed):
        P, run = zz.pivots, zz.running()
        fine = [q.i for q in zf.pivots]
        ct = self.counter
        allc = ct.enumerate(P, run, fine, t)
        old, new, reason = self.best, None, None
        if self.force:
            self.force = False
            okc = [x for x in allc if self.cons(x, hd)]
            if okc and old is not None:
                new = max(okc, key=lambda x: self.adj(x, hd))
                reason = "higher-degree wave turned (top-down consistency)"
                old = None
        if new is not None:
            pass
        elif completed and lock is not None:
            anc = ct.enumerate(P, run, fine, t, anchor=lock[0], anchor_dir=lock[1])
            if anc:
                new, reason = max(anc, key=lambda x: (self.cons(x, hd), self.adj(x, hd))), "new pattern after the completed one"
                completed, lock = False, None
            elif P and P[-1].kind == old.pts[-1].kind and leg_dir(old, old.m) * (P[-1].price - old.pts[-1].price) > 0:
                self.emit(t, "COUNT_INVALIDATED", "Invalidated", "new extreme beyond the end of the completed pattern")
                self._mark_lineage(old, "invalidated", t)
                completed, lock, old = False, None, None
                self.best = None
            else:
                new = old
        elif old is not None:
            ext = [x for x in ct.extend(P, old.pts[:-1], old.d, run, fine, t)
                   if FAMILY[x.pattern] == FAMILY[old.pattern] and self._gates(x, old.m)]
            if ext:
                new = max(ext, key=lambda x: (self.cons(x, hd), len(x.pts), self.adj(x, hd)))
                if new.key() != old.key():
                    if len(new.pts) > len(old.pts):
                        reason = "next point added"
                    elif new.pts[-1] is not old.pts[-1]:
                        reason = "last (candidate) point moved"
                    else:
                        reason = "pattern refined"
            else:
                self.emit(t, "COUNT_INVALIDATED", "Invalidated", "no valid continuation of the count")
                self._mark_lineage(old, "invalidated", t)
                self.best, old = None, None
        if new is None and self.best is None and not completed:
            if allc:
                new = max(allc, key=lambda x: (self.cons(x, hd), self.adj(x, hd)))
                reason = "chosen after invalidation" if self.last_invalid_t is not None else "first count"
        if new is not None:
            # Addendum H: a confirmed wave keeps its label unless an explicit event announces the change first
            moved = []
            for k, p in enumerate(new.pts):
                was = self.conf_pts.get((p.i, p.price))
                lab = deg_label("0" if k == 0 else new.label(k), self.degree)
                if was is not None and was != lab:
                    moved.append(f"{was} at {self.T[p.i]} becomes {lab}")
            if moved:
                self.emit(t, "COUNT_INVALIDATED", "Invalidated",
                          f"count replaced ({reason or 'recount'}): confirmed wave " + "; ".join(moved))
                if self.best is not None:
                    self._mark_lineage(self.best, "invalidated", t)
            self.best = new
            ranked = sorted(allc, key=lambda x: self.adj(x, hd), reverse=True)
            seen, alts = {(new.pattern, new.d, new.wave_now())}, []
            for x in ranked:
                sig = (x.pattern, x.d, x.wave_now())
                if x.key() == new.key() or sig in seen:
                    continue
                seen.add(sig)
                alts.append(x)
                if len(alts) == 2:
                    break
            sc = [self.adj(new, hd)] + [self.adj(a, hd) for a in alts]
            mx = max(sc)
            ex = [math.exp((s - mx) / self.cfg["softmax_temperature"]) for s in sc]
            tot = sum(ex)
            new.conf = round(100 * ex[0] / tot)
            for a, e in zip(alts, ex[1:]):
                a.conf = round(100 * e / tot)
            self.alts = alts
            for j in range(1, new.m):
                self._fix(new, j, t, fixed)
            if reason:
                self.emit(t, "COUNT_UPDATE", "Candidate", reason)
        else:
            self.alts = []
        return completed, lock

    def _gates(self, c, m_old):
        """Proportion gates for legs completed in c beyond the old count's legs (Addendum B)."""
        v = self.counter.val
        Ls = [None] + [abs(v(c.pts[k].price) - v(c.pts[k - 1].price)) for k in range(1, c.m + 1)]
        ds = [None] + [max(1, c.pts[k].i - c.pts[k - 1].i) for k in range(1, c.m + 1)]
        for k in range(max(2, m_old + 1), c.m + 1):
            if k in (2, 4) and Ls[k] < 0.236 * Ls[k - 1]:
                return False
            if k == 3 and ds[3] < 0.382 * ds[1]:
                return False
            if k == 5 and ds[5] < 0.2 * ds[3]:
                return False
        return True

    def _fix(self, c, j, t, fixed):
        p = c.pts[j]
        key = (c.lineage(), j, p.i)
        if key in fixed:
            return
        fixed.add(key)
        lab = deg_label(c.label(j), self.degree)
        self.conf_pts[(p.i, p.price)] = lab
        self.labels.append({"time": self.T[p.i], "price": p.price, "label": lab, "kind": p.kind,
                            "lineage": list(c.lineage()), "status": "confirmed", "issued": self.CT[t]})
        self.emit(t, "WAVE_CONFIRMED", "Confirmed", f"wave {lab} end fixed", bar_i=p.i, price=p.price, label=lab)

    def _mark_lineage(self, c, status, t):
        lin = list(c.lineage())
        for lb in self.labels:
            if lb["lineage"] == lin and lb["status"] == "confirmed" and "status_later" not in lb:
                lb["status_later"], lb["status_time"] = status, self.CT[t]

    # ------------------------------------------------------------------ outputs
    def state(self, clear_conf):
        b = self.best
        st = "unclear"
        if b is not None:  # judge's ruling: clear = a valid primary count exists
            st = "clear"
        elif b is None and self.last_invalid_t is not None and len(self.T) - 1 - self.last_invalid_t <= 5:
            st = "broken"
        out = {"symbol": self.sym, "frame": self.frame, "degree": self.degree, "last_bar": self.T[-1] if self.T else None,
               "last_close": self.C[-1] if self.C else None, "status": st, "count": self.describe(b),
               "higher_dir": self.final_hd, "run_dir": run_dir(b), "conflict": bool(b is not None and self.final_hd
                                                                                    and net_dir(b) not in (0, self.final_hd))}
        if b is not None:
            out.update(pattern=b.pattern, sub=b.sub, d=b.d, wave_now=deg_label(b.wave_now(), self.degree)
                       if not b.complete else "complete", conf=b.conf, inval=None if b.complete else b.inval,
                       inval_side=b.inval_side, ratios=b.ratios, parts=b.parts, rules=b.rules,
                       points=[{"label": deg_label("0" if j == 0 else b.label(j), self.degree), "time": self.T[p.i],
                                "price": p.price, "status": "candidate" if j == b.m and not b.complete else "confirmed"}
                               for j, p in enumerate(b.pts)],
                       alts=[{"count": self.describe(a), "pattern": a.pattern, "wave_now": deg_label(a.wave_now(), self.degree)
                              if not a.complete else "complete", "conf": a.conf, "inval": None if a.complete else a.inval}
                             for a in self.alts])
        out["active"] = self.active
        return out
