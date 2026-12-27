"""Enumerate valid Elliott counts over the latest degree pivots, check strict rules, score by guidelines.

A count = pattern + direction d (price direction of leg 1) + points p0..pm (degree pivots) + a running leg m+1.
Every point is the extreme of the legs on both sides (DFS only steps to a pivot that makes a new extreme,
and stops when price breaks back beyond the current point). Lengths use f(p) = d * value(p),
value = log(price) on log-scale frames, price otherwise, so every leg-1 direction reads as "up".
"""
import math
from bisect import bisect_left, bisect_right

LEGS = {"impulse": 5, "diagonal": 5, "zigzag": 3, "flat": 3, "triangle": 5, "wxy": 3, "wxyxz": 5}
NAMES = {"impulse": "12345", "diagonal": "12345", "zigzag": "ABC", "flat": "ABC", "triangle": "ABCDE",
         "wxy": "WXY", "wxyxz": "WXYXZ"}
FAMILY = {"impulse": "M", "diagonal": "M", "zigzag": "C", "flat": "C", "triangle": "C", "wxy": "C", "wxyxz": "C"}
SHORT = {"impulse": "IMP", "diagonal": "DIAG", "zigzag": "ZZ", "flat": "FLAT", "triangle": "TRI", "wxy": "WXY",
         "wxyxz": "WXYXZ"}


class Count:
    __slots__ = ("pattern", "sub", "d", "pts", "score", "parts", "ratios", "rules", "inval", "inval_side",
                 "limit", "limit_side", "run_ext", "conf")

    def __init__(self, pattern, sub, d, pts):
        self.pattern, self.sub, self.d, self.pts = pattern, sub, d, tuple(pts)
        self.score, self.parts, self.ratios, self.rules = 0.0, {}, {}, []
        self.inval = self.inval_side = self.limit = self.limit_side = self.run_ext = None
        self.conf = None

    @property
    def m(self):
        return len(self.pts) - 1

    @property
    def complete(self):
        return self.m == LEGS[self.pattern]

    def key(self):
        return (self.pattern, self.d, tuple(p.i for p in self.pts))

    def prefix(self):
        return (FAMILY[self.pattern], self.d, tuple(p.i for p in self.pts[:-1]))

    def label(self, k):  # label of point k (k >= 1)
        return NAMES[self.pattern][k - 1]

    def wave_now(self):
        return "after" if self.complete else NAMES[self.pattern][self.m]

    def lineage(self):
        return (FAMILY[self.pattern], self.d, self.pts[0].i)


def band(x, lo, hi):
    if x is None:
        return None
    if lo <= x <= hi:
        return 1.0
    tol = max(0.15, 0.5 * (hi - lo) + 0.1)
    dist = lo - x if x < lo else x - hi
    return max(0.0, 1.0 - dist / tol)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


class Counter:
    def __init__(self, cfg, fcfg):
        self.cfg, self.fcfg = cfg, fcfg
        self.log_scale = fcfg["log_scale"]
        self.lim = cfg["limits"]
        self.W = fcfg["window"]

    def val(self, price):
        return math.log(price) if self.log_scale else price

    # ---------------------------------------------------------------- enumeration
    def enumerate(self, P, running, fine, t, anchor=None, anchor_dir=None):
        """P: degree pivots known at bar t. running: zigzag running extreme. fine: fine pivots known at t."""
        n = len(P)
        if n < 2:
            return []
        out = []
        start = max(0, n - self.W)
        idxs = range(start, n) if anchor is None else [j for j in range(n) if P[j] is anchor]
        for ai in idxs:
            a = P[ai]
            for d in (1, -1):
                if (d == 1 and a.kind != "L") or (d == -1 and a.kind != "H"):
                    continue
                if anchor_dir is not None and d != anchor_dir:
                    continue
                self._dfs(P, [ai], d, running, fine, t, out)
        return out

    def extend(self, P, prefix_pts, d, running, fine, t):
        """Counts that keep prefix_pts (the confirmed points) and add a last point and possibly more."""
        pos = {id(p): j for j, p in enumerate(P)}
        if any(id(p) not in pos for p in prefix_pts):
            return []
        out = []
        self._dfs(P, [pos[id(p)] for p in prefix_pts], d, running, fine, t, out)
        return [c for c in out if len(c.pts) > len(prefix_pts)]

    def _dfs(self, P, path, d, running, fine, t, out):
        m = len(path) - 1
        if m >= 1:
            pts = [P[j] for j in path]
            for c in self._evaluate(pts, d, P, path[-1], running, fine, t):
                out.append(c)
        if m >= 5:
            return
        k = m + 1
        s = d if k % 2 == 1 else -d          # price direction of leg k
        end_kind = "H" if s == 1 else "L"
        last = P[path[-1]]
        best = None
        if m >= 1:  # prune: leg 2 may not retrace more than 200% of leg 1 (largest allowed, expanded flat B)
            pass
        for j in range(path[-1] + 1, len(P)):
            q = P[j]
            if q.kind == end_kind:
                if best is None or s * q.price > s * best:
                    best = q.price
                    if k == 2:
                        f0, f1, f2 = (d * self.val(P[path[0]].price), d * self.val(P[path[1]].price),
                                      d * self.val(q.price))
                        if (f1 - f2) > self.lim["flat_max_b"] * (f1 - f0):
                            break
                    self._dfs(P, path + [j], d, running, fine, t, out)
            else:
                if s * q.price < s * last.price:
                    break

    # ---------------------------------------------------------------- running leg
    def _running(self, P, li, running, d, m):
        """For the leg after point P[li]: is P[li] still the extreme against it, and how far has it run?"""
        last = P[li]
        s = d if (m + 1) % 2 == 1 else -d
        ext = None
        for q in P[li + 1:]:
            if q.kind == last.kind:
                if s * q.price < s * last.price:
                    return False, None
            elif ext is None or s * q.price > s * ext:
                ext = q.price
        if running is not None:
            kind, price, _ = running
            if kind == last.kind:
                if s * price < s * last.price:
                    return False, None
            elif ext is None or s * price > s * ext:
                ext = price
        return True, ext

    # ---------------------------------------------------------------- evaluation
    def _evaluate(self, pts, d, P, li, running, fine, t):
        m = len(pts) - 1
        ok, ext = self._running(P, li, running, d, m)
        if not ok:
            return []
        f = [d * self.val(p.price) for p in pts]
        L = [None] + [abs(f[k] - f[k - 1]) for k in range(1, m + 1)]
        if any(x is not None and x <= 0 for x in L):
            return []
        dur = [None] + [max(1, pts[k].i - pts[k - 1].i) for k in range(1, m + 1)]
        fe = d * self.val(ext) if ext is not None else None
        subs = [None] + [self._nsub(fine, pts[k - 1].i, pts[k].i) for k in range(1, m + 1)]
        res = []
        pats = ["impulse", "zigzag"]
        if m >= 2:
            pats += ["flat", "wxy"]
        if m >= 3:
            pats += ["triangle"]
        if m >= 4:
            pats += ["diagonal", "wxyxz"]
        for pat in pats:
            if m > LEGS[pat]:
                continue
            c = getattr(self, "_" + pat)(pts, d, f, L, dur, fe, subs, m)
            if c is not None:
                c.run_ext = ext
                self._score(c, f, L, dur, subs, m)
                res.append(c)
        return res

    def _nsub(self, fine, i0, i1):
        """fine: sorted bar indices of fine pivots known at t. Sub-swings of a leg = inner fine pivots + 1."""
        if fine is None:
            return None
        return 1 + max(0, bisect_left(fine, i1) - bisect_right(fine, i0))

    def _price(self, fval, d):
        v = fval * d
        return math.exp(v) if self.log_scale else v

    def _set_inval(self, c, k, d, f):
        """Invalidation = point k: trading beyond it against the count breaks the labelling."""
        c.inval = c.pts[k].price
        c.inval_side = "below" if d == 1 else "above"
        # direction of the break in price terms depends on which way f increases
        if f[k] is not None:
            c.inval_side = "below" if d == 1 else "above"

    def _inval_dir(self, c, k, against_up):
        """against_up: the break happens when f goes BELOW f[k] (True) or ABOVE (False)."""
        c.inval = c.pts[k].price
        up_price = (c.d == 1)  # f up == price up
        if against_up:
            c.inval_side = "below" if up_price else "above"
        else:
            c.inval_side = "above" if up_price else "below"

    def _limit(self, c, fval, above_f):
        c.limit = self._price(fval, c.d)
        up_price = (c.d == 1)
        c.limit_side = ("above" if up_price else "below") if above_f else ("below" if up_price else "above")

    # ---- motive
    def _impulse(self, pts, d, f, L, dur, fe, subs, m):
        sub = None
        if m >= 2 and not f[2] > f[0]:
            return None
        if m >= 3 and not f[3] > f[1]:
            return None
        if m >= 4 and not f[4] > f[1]:
            return None
        if m == 5:
            if L[3] < L[1] and L[3] < L[5]:
                return None
            if not f[5] > f[3]:
                if L[5] < 0.382 * L[4]:
                    return None
                sub = "truncated"
        # running leg checks
        if m == 1 and fe is not None and not fe > f[0]:
            return None
        if m == 3 and fe is not None and not fe > f[1]:
            return None
        c = Count("impulse", sub, d, pts)
        c.rules = ["w2 not beyond w1 start", "w3 beyond w1 end", "w3 not the shortest", "w4 no overlap with w1"]
        if m == 4 and L[3] < L[1]:
            if fe is not None and fe - f[4] >= L[3]:
                return None
            self._limit(c, f[4] + L[3], True)
        inv = {1: 0, 2: 2, 3: 1, 4: 4, 5: 5}[m]
        self._inval_dir(c, inv, against_up=(m != 5))
        if m == 5:  # complete: trading beyond the end of 5 means wave 5 is extending (not an invalidation of 1-4)
            self._inval_dir(c, 4, against_up=True)
        return c

    def _diagonal(self, pts, d, f, L, dur, fe, subs, m):
        if m < 4:
            return None
        if not (f[2] > f[0] and f[3] > f[1] and f[4] < f[1] and f[4] > f[2]):
            return None
        if L[1] > L[3] and L[2] > L[4]:
            sub = "contracting"
            if m == 5 and not (L[5] < L[3] and f[5] > f[3] - 1e-12 or L[5] < L[3]):
                return None
        elif L[1] < L[3] and L[2] < L[4]:
            sub = "expanding"
            if m == 5 and not L[5] > L[3]:
                return None
        else:
            return None
        if m == 5 and L[3] < L[1] and L[3] < L[5]:
            return None
        c = Count("diagonal", sub, d, pts)
        c.rules = ["w2 not beyond w1 start", "w3 not the shortest", "w4 overlap allowed (diagonal only)",
                   "w4 not beyond w3 start", sub + " shape"]
        if m == 4 and sub == "contracting":
            if fe is not None and fe - f[4] >= L[3]:
                return None
            self._limit(c, f[4] + L[3], True)
        self._inval_dir(c, 2 if m == 4 else 4, against_up=True)
        return c

    # ---- corrective
    def _zigzag(self, pts, d, f, L, dur, fe, subs, m):
        if m >= 2 and not (L[2] < self.lim["zigzag_max_b"] * L[1]):
            return None
        if m >= 3 and not f[3] > f[1]:
            return None
        if m == 1 and fe is not None and not (f[1] - fe) < self.lim["zigzag_max_b"] * L[1]:
            return None
        c = Count("zigzag", None, d, pts)
        c.rules = ["B retraces less than 90% of A", "C beyond A end"]
        self._inval_dir(c, {1: 0, 2: 2, 3: 2}[m], against_up=True if m != 1 else True)
        if m == 3:
            self._inval_dir(c, 3, against_up=False)
        return c

    def _flat(self, pts, d, f, L, dur, fe, subs, m):
        rb = L[2] / L[1]
        if not (self.lim["flat_min_b"] <= rb <= self.lim["flat_max_b"]):
            return None
        sub = "regular" if rb <= 1.05 else "expanded"
        if m == 3:
            rc = L[3] / L[1]
            if rb <= 1.05:
                if not 0.8 <= rc <= 1.7:
                    return None
            elif f[3] > f[1]:
                if rc > self.lim["flat_max_c"]:
                    return None
                sub = "expanded"
            else:
                if rc < 0.5:
                    return None
                sub = "running"
        c = Count("flat", sub, d, pts)
        c.rules = ["B retraces 90-200% of A", "C per flat type"]
        if m == 2:
            self._inval_dir(c, 2, against_up=True)
        else:
            self._inval_dir(c, 3, against_up=False)
        return c

    def _triangle(self, pts, d, f, L, dur, fe, subs, m):
        if m < 3:
            return None
        con = f[2] > f[0] and f[3] < f[1] and (m < 4 or f[4] > f[2]) and (m < 5 or f[5] < f[3])
        exp_ = f[2] < f[0] and f[3] > f[1] and (m < 4 or f[4] < f[2]) and (m < 5 or f[5] > f[3])
        if not (con or exp_):
            return None
        sub = "contracting" if con else "expanding"
        if con and fe is not None and m < 5:  # the running leg may not pass the end of the leg two back
            k2 = m - 1
            if (m % 2 == 0 and not fe < f[k2 + 0] + 0 and False):
                return None
            if m == 3 and not fe > f[2]:
                return None
            if m == 4 and not fe < f[3]:
                return None
        c = Count("triangle", sub, d, pts)
        c.rules = ["five legs A-E", sub + " boundaries"]
        self._inval_dir(c, m - 1 if m < 5 else 4, against_up=(m % 2 == 1))
        if sub == "expanding":  # no fixed level for an expanding triangle: shown as none, and none is enforced
            c.inval, c.inval_side = None, None
        return c

    def _corrective_leg(self, n):
        return n is not None and n in (3, 7, 11)

    def _wxy(self, pts, d, f, L, dur, fe, subs, m):
        if m < 2:
            return None
        if not (L[2] < L[1] and L[2] >= 0.2 * L[1]):
            return None
        if not self._corrective_leg(subs[1]):
            return None
        if m == 3 and not (0.5 <= L[3] / L[1] <= 2.0 and self._corrective_leg(subs[3])):
            return None
        c = Count("wxy", None, d, pts)
        c.rules = ["W and Y corrective (3/7 sub-swings)", "X less than 100% of W"]
        self._inval_dir(c, 0 if m == 1 else 2, against_up=True)
        if m == 3:
            self._inval_dir(c, 3, against_up=False)
        return c

    def _wxyxz(self, pts, d, f, L, dur, fe, subs, m):
        if m < 4:
            return None
        if not (f[2] > f[0] and f[3] > f[1] and f[4] > f[2] and L[2] < L[1] and L[4] < L[3]):
            return None
        if not (self._corrective_leg(subs[1]) and self._corrective_leg(subs[3])):
            return None
        if m == 5 and not (self._corrective_leg(subs[5]) and f[5] > f[3]):
            return None
        c = Count("wxyxz", None, d, pts)
        c.rules = ["W, Y, Z corrective", "X waves less than 100%"]
        self._inval_dir(c, 4 if m == 4 else 5, against_up=(m == 4))
        return c

    # ---------------------------------------------------------------- scoring
    def _score(self, c, f, L, dur, subs, m):
        pat, P = c.pattern, {}
        r = {}
        if pat in ("impulse", "diagonal", "wxyxz"):
            if m >= 2:
                r["w2/w1"] = L[2] / L[1]
            if m >= 3:
                r["w3/w1"] = L[3] / L[1]
            if m >= 4:
                r["w4/w3"] = L[4] / L[3]
            if m >= 5:
                r["w5/w1"] = L[5] / L[1]
                r["w5/(0-3)"] = L[5] / (f[3] - f[0])
        else:
            if m >= 2:
                r["B/A"] = L[2] / L[1]
            if m >= 3:
                r["C/A"] = L[3] / L[1]
            if m >= 4:
                r["D/C"] = L[4] / L[3]
            if m >= 5:
                r["E/D"] = L[5] / L[4]
        c.ratios = {k: round(v, 3) for k, v in r.items()}
        if pat == "impulse":
            P["fib"] = mean([band(r.get("w2/w1"), 0.5, 0.786),
                             max(band(r["w3/w1"], 1.5, 1.75), band(r["w3/w1"], 2.45, 2.8)) if m >= 3 else None,
                             band(r.get("w4/w3"), 0.382, 0.5),
                             max(band(r["w5/w1"], 0.9, 1.1), band(r["w5/(0-3)"], 0.55, 0.68)) if m >= 5 else None])
        elif pat == "diagonal":
            P["fib"] = mean([band(r.get("w2/w1"), 0.5, 0.886), band(r.get("w4/w3"), 0.5, 0.886)])
        elif pat == "wxyxz":
            P["fib"] = mean([band(r.get("w2/w1"), 0.382, 0.786), band(r.get("w4/w3"), 0.382, 0.786)])
        elif pat == "zigzag":
            P["fib"] = mean([band(r.get("B/A"), 0.382, 0.786),
                             max(band(r["C/A"], 0.9, 1.1), band(r["C/A"], 1.5, 1.7)) if m >= 3 else None])
        elif pat == "flat":
            tgt = {"regular": (0.9, 1.1), "expanded": (1.4, 1.7), "running": (0.6, 0.9)}[c.sub]
            P["fib"] = mean([band(r.get("C/A"), *tgt) if m >= 3 else None])
        elif pat == "triangle":
            lo, hi = (0.55, 0.85) if c.sub == "contracting" else (1.15, 1.6)
            P["fib"] = mean([band(L[k] / L[k - 1], lo, hi) for k in range(2, m + 1)])
        elif pat == "wxy":
            P["fib"] = mean([band(r.get("B/A"), 0.382, 0.786),
                             max(band(r["C/A"], 0.9, 1.1), band(r["C/A"], 1.5, 1.7)) if m >= 3 else None])
        motive = pat in ("impulse", "diagonal")
        if motive and m >= 4:
            deep2, deep4 = L[2] / L[1] >= 0.5, L[4] / L[3] >= 0.5
            tr = dur[2] / dur[4]
            P["alternation"] = mean([1.0 if deep2 != deep4 else 0.5, 1.0 if (tr >= 1.6 or tr <= 0.625) else 0.5])
        if motive and m >= 3:
            q = self.lim["w3_min_time_vs_w1"]
            P["time"] = mean([min(1.0, dur[3] / (q * dur[1])), min(1.0, dur[5] / (0.25 * dur[3])) if m >= 5 else None])
            s1, s3 = L[1] / dur[1], L[3] / dur[3]
            P["momentum"] = mean([min(1.0, s3 / s1), min(1.0, s3 / (L[5] / dur[5])) if m >= 5 else None])
        elif not motive and m >= 2:
            P["time"] = mean([band(dur[k] / dur[1], 0.382, 2.618) for k in range(2, m + 1)])
        fit = []
        for k in range(1, m + 1):
            n = subs[k]
            if n is None:
                continue
            motive_leg = (motive and k % 2 == 1) or (pat in ("zigzag",) and k in (1, 3)) or (pat == "flat" and k == 3)
            if motive_leg:
                fit.append(1.0 if n % 4 == 1 and n > 1 else (0.6 if n == 1 else 0.25))
            else:
                fit.append(1.0 if n in (3, 7, 11) else (0.6 if n == 1 else 0.3))
        P["structure"] = mean(fit)
        P["prior"] = self.cfg["priors"]["truncated" if c.sub == "truncated" else pat]
        P["coverage"] = m / 5.0
        w = self.cfg["weights"]
        num = sum(w[k] * (0.5 if P.get(k) is None else P[k]) for k in w)
        c.score = num / sum(w.values())
        c.parts = {k: (round(v, 3) if v is not None else None) for k, v in P.items()}
