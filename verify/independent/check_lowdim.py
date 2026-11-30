#!/usr/bin/env python3
"""Referee's low-dimension checks (exact where stated). Standard library only.

1. Phi_3 = T Phi_2 and Phi_4 = T Phi_3 computed exactly with the referee's own implementation of
   (6.2)-(6.5) (same operator code as verify_lambda0.py, generic knots). Reports V_{i,3}, V_{i,4}
   exactly and the exact minimum of b_{i,4} on each band (Lemma 6.4 asks for >= 3/10000).
2. Table 6.1 closed forms compared with the direct formulas (6.3)-(6.5) at many rational points.
3. Monte Carlo of the membership rule of Definition 2.1 for d = 3, 4 against the exact volumes
   (a check that the operator matches the sets; evidence only, not a proof).
4. Random search for violations of Lemma 3.1 (no upward carry) for d = 3, 4, 5, with a negative
   control in which the outer clip is raised by 0.06 (evidence only).
Usage: python3 -I -B check_lowdim.py
"""
import sys, random, math
from fractions import Fraction as Fr
from bisect import bisect_right

HALF, QUARTER, THREEQ = Fr(1, 2), Fr(1, 4), Fr(3, 4)
T = {"A": Fr(-187, 1000), "B": Fr(-2323, 10000)}
AA = {"A": Fr(299, 250), "B": Fr(178, 125)}
G0 = {"A": Fr(0), "B": Fr(1, 42)}
G1 = {"A": Fr(0), "B": Fr(-9, 50)}
FAILS = []
def fail(m):
    FAILS.append(m); print("FAIL:", m)

class Spline:
    def __init__(self, knots, vals):
        self.k = list(knots); self.v = [Fr(x) for x in vals]
        self.cum = [Fr(0)]
        for j in range(len(self.k) - 1):
            self.cum.append(self.cum[-1] + (self.k[j+1] - self.k[j]) * (self.v[j] + self.v[j+1]) / 2)
    def cell(self, x):
        if x < self.k[0] or x > self.k[-1]:
            raise ValueError("outside")
        j = bisect_right(self.k, x) - 1
        return min(j, len(self.k) - 2)
    def __call__(self, x):
        j = self.cell(x); a, b = self.k[j], self.k[j+1]
        return self.v[j] + (self.v[j+1] - self.v[j]) * (x - a) / (b - a)
    def integral_to(self, x):
        j = self.cell(x); a, b = self.k[j], self.k[j+1]; tau = x - a
        return self.cum[j] + self.v[j] * tau + (self.v[j+1] - self.v[j]) / (b - a) * tau * tau / 2
    def total(self):
        return self.cum[-1]

def g(i, x): return max(Fr(0), G0[i] + G1[i] * x)
def hfun(i, u): return 2 * T[i] + 2 * AA[i] * u
def lims_low(i, x): return g(i, x), min(THREEQ, HALF + T[i] + AA[i] * x)
def parts_up(i, u):
    hh = hfun(i, u); G = 2 * g(i, u)
    ell = max(Fr(0), min(hh + HALF, G) - hh); e = max(hh, G); phi = max(e, min(HALF, hh + HALF))
    return ell, e, phi

class State:
    def __init__(self, low, up, c):
        self.low, self.up, self.c = low, up, c
        self.Phalf = low["B"].total()
    def P(self, y):
        if y <= HALF: return self.low["B"].integral_to(y)
        return self.Phalf + self.up["B"].integral_to(y)
    def row(self, i, band, s):
        if band == "low":
            a, b = lims_low(i, s); return self.P(b) - self.P(a)
        ell, e, phi = parts_up(i, s)
        return ell * self.c["A"] + 2 * (self.P(HALF + phi / 2) - self.P(HALF + e / 2))

def affine_through(f, p, q):
    x1, x2 = p + (q - p) / 3, p + 2 * (q - p) / 3
    y1, y2 = f(x1), f(x2); c1 = (y2 - y1) / (x2 - x1); c0 = y1 - c1 * x1
    for x in (p, (p + q) / 2, q):
        if f(x) != c0 + c1 * x: raise ValueError("not affine")
    return (c0, c1)

def crossings(funcs, lo, hi):
    pts = set()
    for a in range(len(funcs)):
        for b in range(a + 1, len(funcs)):
            (p0, p1), (q0, q1) = funcs[a], funcs[b]
            if p1 != q1:
                x = (q0 - p0) / (p1 - q1)
                if lo < x < hi: pts.add(x)
    return pts

def partition(st, i, band):
    K = sorted(set(st.low["B"].k) | set(st.up["B"].k))
    if band == "low":
        A, B = Fr(0), HALF
        base = [(Fr(0), Fr(0)), (THREEQ, Fr(0)), (HALF + T[i], AA[i])] + ([(G0[i], G1[i])] if G1[i] else [])
        ing = [lambda x: lims_low(i, x)[0], lambda x: lims_low(i, x)[1]]; lim = [0, 1]
        outk = st.low[i].k
    else:
        A, B = Fr(0), QUARTER
        base = [(Fr(0), Fr(0)), (HALF, Fr(0)), (2*T[i], 2*AA[i]), (2*T[i] + HALF, 2*AA[i])] + ([(2*G0[i], 2*G1[i])] if G1[i] else [])
        ing = [lambda u: parts_up(i, u)[0], lambda u: HALF + parts_up(i, u)[1] / 2, lambda u: HALF + parts_up(i, u)[2] / 2]; lim = [1, 2]
        outk = [k - HALF for k in st.up[i].k]
    pts0 = [A] + sorted(crossings(base, A, B)) + [B]
    pts = set(pts0)
    for p, q in zip(pts0, pts0[1:]):
        fm = [affine_through(f, p, q) for f in ing]
        if band == "up" and fm[1] == fm[2]: continue
        for li in lim:
            c0, c1 = fm[li]
            if c1 == 0: continue
            ya, yb = sorted((c0 + c1 * p, c0 + c1 * q))
            for k in K:
                if ya < k < yb:
                    x = (k - c0) / c1
                    if p < x < q: pts.add(x)
    for k in outk:
        if A <= k <= B: pts.add(k)
    return sorted(pts)

def bern(q0, qm, q2): return 2 * qm - (q0 + q2) / 2
def quad_min(q0, q1, q2):
    A2 = q0 - 2*q1 + q2; B1 = 2*(q1 - q0); best = min(q0, q2)
    if A2 > 0:
        z = -B1 / (2*A2)
        if 0 < z < 1: best = min(best, q0 - B1*B1/(4*A2))
    return best

def apply_T_linear(st):
    """T st, assuming (and checking) that each row is affine on each piece: returns a spline State."""
    low, up, c = {}, {}, {}
    for i in ("A", "B"):
        for band in ("low", "up"):
            pts = partition(st, i, band)
            vals = [st.row(i, band, s) for s in pts]
            for (l, r), (vl, vr) in zip(zip(pts, pts[1:]), zip(vals, vals[1:])):
                if st.row(i, band, (l + r) / 2) != (vl + vr) / 2 or st.row(i, band, l + (r - l) / 5) != vl + (vr - vl) / 5:
                    fail("row of T Phi_2 not affine on a piece")
            if band == "low": low[i] = Spline(pts, vals)
            else: up[i] = Spline([HALF + s for s in pts], vals)
        c[i] = st.low[i].total() + st.up[i].total()
    return State(low, up, c)

def main():
    # ---- 1. exact Phi_2 -> Phi_3 -> Phi_4 ----
    low2 = {i: Spline([Fr(0), HALF], [HALF, HALF]) for i in "AB"}
    up2 = {i: Spline([HALF, THREEQ], [0, 0]) for i in "AB"}
    c2 = {i: HALF for i in "AB"}                  # V_{i,1} = 1/2
    Phi2 = State(low2, up2, c2)
    Phi3 = apply_T_linear(Phi2)
    print("scalars of Phi_3 (= V_{i,2}):", Phi3.c)
    V3 = {i: Phi3.low[i].total() + Phi3.up[i].total() for i in "AB"}
    print("V_A3 =", V3["A"], "~", float(V3["A"]), "| manuscript App. B: 632969/4784000:", V3["A"] == Fr(632969, 4784000))
    print("V_B3 =", V3["B"], "~", float(V3["B"]), "| manuscript App. B: 122611574611889/906557702400000:", V3["B"] == Fr(122611574611889, 906557702400000))
    if V3["A"] != Fr(632969, 4784000): fail("V_A3 differs from App. B")
    if V3["B"] != Fr(122611574611889, 906557702400000): fail("V_B3 differs from App. B")
    # Phi_4 = T Phi_3: rows are piecewise quadratic; exact minimum on every piece
    mins, V4 = {}, {}
    for i in "AB":
        tot = Fr(0)
        for band in ("low", "up"):
            pts = partition(Phi3, i, band)
            best = None
            for l, r in zip(pts, pts[1:]):
                q0, qm, q2 = Phi3.row(i, band, l), Phi3.row(i, band, (l + r) / 2), Phi3.row(i, band, r)
                q1 = bern(q0, qm, q2)
                ql = Phi3.row(i, band, l + (r - l) / 4)
                if ql != (3*q0 + 6*qm - q2) / 8: fail("b_{i,4} not one quadratic on a piece")
                mn = quad_min(q0, q1, q2)
                best = mn if best is None else min(best, mn)
                tot += (r - l) * (q0 + 4*qm + q2) / 6     # Simpson, exact for quadratics
            mins[(i, band)] = best
        V4[i] = tot
    exp_min = {("A","low"): Fr(153705062999, 2260742400000), ("A","up"): Fr(1341262929241, 353241000000000),
               ("B","low"): Fr(121024262999, 2260742400000), ("B","up"): Fr(9835074132227, 4415512500000000)}
    for key, mn in mins.items():
        print("min b_%s,4 on %s band = %s ~ %.9f ; >= 3/10000: %s ; equals App. B value: %s"
              % (key[0], key[1], mn, float(mn), mn >= Fr(3, 10000), mn == exp_min[key]))
        if mn < Fr(3, 10000): fail("Lemma 6.4 bound fails")
        if mn != exp_min[key]: fail("min b_%s,4 on %s band differs from App. B" % key)
    print("V_A4 =", V4["A"], "~", float(V4["A"]), "; equals 3914657880898306823893399/52238990958003682560000000:", V4["A"] == Fr(3914657880898306823893399, 52238990958003682560000000))
    if V4["A"] != Fr(3914657880898306823893399, 52238990958003682560000000): fail("V_A4 differs from its stated exact value")
    print("V_B4 =", V4["B"], "~", float(V4["B"]))

    # ---- 2. Table 6.1 versus (6.3)-(6.5) ----
    F = Fr
    tab = {
     ("A","low"): [((F(0), F(19,52)), lambda x: (None, F(0), F(313,1000) + F(299,250)*x)),
                   ((F(19,52), HALF), lambda x: (None, F(0), THREEQ))],
     ("B","low"): [((F(0), F(25,189)), lambda x: (None, F(1,42) - F(9,50)*x, F(2677,10000) + F(178,125)*x)),
                   ((F(25,189), F(4823,14240)), lambda x: (None, F(0), F(2677,10000) + F(178,125)*x)),
                   ((F(4823,14240), HALF), lambda x: (None, F(0), THREEQ))],
     ("A","up"): [((F(0), F(187,1196)), lambda u: (F(187,500) - F(299,125)*u, HALF, F(563,1000) + F(299,250)*u)),
                  ((F(187,1196), QUARTER), lambda u: (F(0), F(313,1000) + F(299,250)*u, THREEQ))],
     ("B","up"): [((F(0), F(1283,336840)), lambda u: (HALF, None, None)),
                  ((F(1283,336840), F(25,189)), lambda u: (F(53783,105000) - F(401,125)*u, F(11,21) - F(9,50)*u, F(5177,10000) + F(178,125)*u)),
                  ((F(25,189), F(2323,14240)), lambda u: (F(2323,5000) - F(356,125)*u, HALF, F(5177,10000) + F(178,125)*u)),
                  ((F(2323,14240), QUARTER), lambda u: (F(0), F(2677,10000) + F(178,125)*u, THREEQ))],
    }
    rng = random.Random(7)
    ntested = 0
    for (i, band), rows in tab.items():
        for (lo, hi), fn in rows:
            for k in range(301):
                s = lo + (hi - lo) * F(k, 300) if k < 300 else lo + (hi - lo) * F(rng.randint(1, 9999), 10000)
                ell_t, a_t, b_t = fn(s)
                if band == "low":
                    a_d, b_d = lims_low(i, s)
                    ok = (a_t == a_d and b_t == b_d)
                else:
                    ell_d, e_d, phi_d = parts_up(i, s)
                    if a_t is None:   # region without integral
                        ok = (ell_t == ell_d and e_d == phi_d)
                    else:
                        ok = (ell_t == ell_d and a_t == HALF + e_d / 2 and b_t == HALF + phi_d / 2)
                ntested += 1
                if not ok: fail("Table 6.1 mismatch type %s band %s at %s" % (i, band, s))
    print("Table 6.1 checked against (6.3)-(6.5) at", ntested, "rational points (region ends included)")

    # ---- 3. Monte Carlo of Definition 2.1 ----
    t = {k: float(v) for k, v in T.items()}; a = {k: float(v) for k, v in AA.items()}
    g0 = {k: float(v) for k, v in G0.items()}; g1 = {k: float(v) for k, v in G1.items()}
    def gf(i, x): return max(0.0, g0[i] + g1[i] * x)
    def in_S(i, d, X, bump=0.0):
        if d == 1: return 0 < X[0] < 0.5
        if d == 2: return 0 < X[0] < 0.5 and 0 < X[1] < 0.5
        x = X[0]; y = X[1:]
        if 0 < x < 0.5:
            return in_S("B", d - 1, y, bump) and gf(i, x) < y[0] < 0.5 + t[i] + a[i] * x + bump
        if 0.5 < x < 0.75:
            return in_G(i, d, x - 0.5, tuple((2 * c) % 1.0 for c in y), bump)
        return False
    def in_G(i, d, u, Y, bump=0.0):
        if d == 2: return False
        h = 2 * t[i] + 2 * a[i] * u
        s = h + ((Y[0] - h) % 1.0)
        if not (h < s < h + 0.5): return False
        G = 2 * gf(i, u)
        if s < G: return in_S("A", d - 2, Y[1:], bump)
        if G < s < 0.5: return in_G("B", d - 1, s / 2, Y[1:], bump)
        return False
    mc = random.Random(20261128)
    n = 400000
    for d, Vex in ((3, V3), (4, V4)):
        for i in "AB":
            hits = sum(1 for _ in range(n) if in_S(i, d, tuple(mc.random() for _ in range(d))))
            p = hits / n; se = math.sqrt(p * (1 - p) / n)
            z = (p - float(Vex[i])) / se
            print("MC d=%d type %s: %.5f +- %.5f (exact %.5f), deviation %.2f standard errors" % (d, i, p, se, float(Vex[i]), z))
            if abs(z) > 4.5: fail("Monte Carlo disagrees with the operator")

    # ---- 4. Lemma 3.1 random search with negative control ----
    def lower_point(i, d, bump):
        while True:
            X = tuple(mc.random() for _ in range(d))
            if X[0] < 0.5 and in_S(i, d, X, bump): return X
    for bump in (0.0, 0.06):
        viol = 0; tried = 0
        for d in (3, 4, 5):
            for i in "AB":
                for _ in range(3000):
                    X1 = lower_point(i, d, bump); X3 = lower_point(i, d, bump)
                    if X1[0] + X3[0] >= 0.5: continue
                    tried += 1
                    u = (X1[0] + X3[0]) / 2
                    Y = tuple((p + q) % 1.0 for p, q in zip(X1[1:], X3[1:]))
                    if in_G(i, d, u, Y, bump): viol += 1
        print("Lemma 3.1 search, outer clip raised by %.2f: %d pairs tried, %d with y+y' in G (expect 0 at bump 0)" % (bump, tried, viol))
        if bump == 0.0 and viol: fail("Lemma 3.1 violated in random search")
        if bump > 0.0 and not viol: fail("negative control found no pair (outer clip raised by %.2f)" % bump)
    print("RESULT:", "FAIL" if FAILS else "PASS")
    return 1 if FAILS else 0

if __name__ == "__main__":
    sys.exit(main())
