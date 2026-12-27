"""Causal pivots. A pivot is known only from the bar whose CLOSE confirms the reversal (conf index).

ZigZag on high/low: while seeking a high, the running high is tracked; when a close falls k x ATR below it,
the running high becomes an H pivot (its own bar index i, confirmed at bar conf). Mirror for lows.
ATR is Wilder's, using bars up to and including the current bar only.
"""


class Pivot:
    __slots__ = ("i", "price", "kind", "conf")

    def __init__(self, i, price, kind, conf):
        self.i, self.price, self.kind, self.conf = i, price, kind, conf

    def __repr__(self):
        return f"{self.kind}{self.i}@{self.price:g}"


class ZigZag:
    def __init__(self, k, n=14):
        self.k, self.n = k, n
        self.atr, self.trs, self.pc = None, [], None
        self.H, self.L = [], []
        self.dir = 0              # +1 seeking a high (last pivot L), -1 seeking a low (last pivot H), 0 none yet
        self.hi = self.lo = None  # (price, index) running extremes
        self.pivots = []

    def update(self, i, h, l, c):
        tr = h - l if self.pc is None else max(h - l, abs(h - self.pc), abs(l - self.pc))
        self.pc = c
        self.H.append(h)
        self.L.append(l)
        if self.atr is None:
            self.trs.append(tr)
            if len(self.trs) == self.n:
                self.atr = sum(self.trs) / self.n
        else:
            self.atr = (self.atr * (self.n - 1) + tr) / self.n
        if self.hi is None or h > self.hi[0]:
            if self.dir >= 0:
                self.hi = (h, i)
        if self.lo is None or l < self.lo[0]:
            if self.dir <= 0:
                self.lo = (l, i)
        if self.atr is None:
            return None
        th = self.k * self.atr
        if self.dir >= 0 and c <= self.hi[0] - th:
            p = Pivot(self.hi[1], self.hi[0], "H", i)
            self.pivots.append(p)
            self.dir = -1
            if p.i < i:
                seg = self.L[p.i + 1:i + 1]
                m = min(seg)
                self.lo = (m, p.i + 1 + seg.index(m))
            else:  # pivot confirmed on its own bar: the next extreme starts on the next bar (no two pivots on one bar)
                self.lo = None
            return p
        if self.dir <= 0 and c >= self.lo[0] + th:
            p = Pivot(self.lo[1], self.lo[0], "L", i)
            self.pivots.append(p)
            self.dir = 1
            if p.i < i:
                seg = self.H[p.i + 1:i + 1]
                m = max(seg)
                self.hi = (m, p.i + 1 + seg.index(m))
            else:
                self.hi = None
            return p
        return None

    def running(self):
        """Unconfirmed extreme of the current swing: ('H', price, i) while seeking a high, ('L', ...) for a low."""
        if self.dir == 1 and self.hi is not None:
            return ("H", self.hi[0], self.hi[1])
        if self.dir == -1 and self.lo is not None:
            return ("L", self.lo[0], self.lo[1])
        return None
