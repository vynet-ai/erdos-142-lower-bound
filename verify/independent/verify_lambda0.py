#!/usr/bin/env python3
"""Independent exact verifier for Proposition 7.3 of MANUSCRIPT.md.

Written by the referee from the manuscript's text only: the parameters (2.1), (2.2),
the operator (6.2) to (6.5) (used directly, NOT through Table 6.1), Definition 7.1
(spline states), Definition 7.2 (partition), Lemma 7.1 and the Bernstein test of
Lemma 7.2(i). Prime's verifier code was not read before this file was written.

Exact rational arithmetic (fractions.Fraction), Python standard library only.
Every inequality is checked with an explicit 'if ...: fail(...)' (not assert), so
running with -O does not disable the checks.

Usage: python3 -I -B verify_lambda0.py <path of tower-absorbing-spline.json>
"""
import sys, json, hashlib, random
from bisect import bisect_right
from fractions import Fraction as Fr

EXPECTED_SHA = "bfbee8f23e0bc1da472b130df9db330c8e75ea2e71b03cb532ee18e5220f7ac6"
LAM0 = Fr(1119, 2000)
HALF, QUARTER, THREEQ = Fr(1, 2), Fr(1, 4), Fr(3, 4)

# Parameters (2.1), (2.2) as printed in the manuscript.
T = {"A": Fr(-187, 1000), "B": Fr(-2323, 10000)}
AA = {"A": Fr(299, 250), "B": Fr(178, 125)}
G0 = {"A": Fr(0), "B": Fr(1, 42)}        # gate g_i(x) = max(0, G0 + G1 x)
G1 = {"A": Fr(0), "B": Fr(-9, 50)}

FAILS = []
def fail(msg):
    FAILS.append(msg)
    if len(FAILS) <= 20:
        print("FAIL:", msg)

def floor_fr(q):
    return q.numerator // q.denominator


class Spline:
    """Continuous piecewise-affine function on [knots[0], knots[-1]]."""
    def __init__(self, knots, vals):
        self.k = list(knots)
        self.v = [Fr(x) for x in vals]
        if len(self.k) != len(self.v) or len(self.k) < 2:
            raise ValueError("bad spline")
        for a, b in zip(self.k, self.k[1:]):
            if not a < b:
                raise ValueError("knots not increasing")
        # cumulative integrals at knots (trapezoids)
        self.cum = [Fr(0)]
        for j in range(len(self.k) - 1):
            self.cum.append(self.cum[-1] + (self.k[j + 1] - self.k[j]) * (self.v[j] + self.v[j + 1]) / 2)

    def cell(self, x):
        if x < self.k[0] or x > self.k[-1]:
            raise ValueError("outside spline domain: %s" % x)
        j = bisect_right(self.k, x) - 1
        if j >= len(self.k) - 1:
            j = len(self.k) - 2
        return j

    def __call__(self, x):
        j = self.cell(x)
        a, b = self.k[j], self.k[j + 1]
        return self.v[j] + (self.v[j + 1] - self.v[j]) * (x - a) / (b - a)

    def integral_to(self, x):
        """int_{k0}^{x} of the spline."""
        j = self.cell(x)
        a, b = self.k[j], self.k[j + 1]
        tau = x - a
        slope = (self.v[j + 1] - self.v[j]) / (b - a)
        return self.cum[j] + self.v[j] * tau + slope * tau * tau / 2

    def total(self):
        return self.cum[-1]


class State:
    """Spline state Psi = (v_A, c_A, v_B, c_B) of Definition 7.1."""
    def __init__(self, low, up, scal):
        self.low, self.up, self.c = low, up, scal   # dicts keyed by 'A','B'
        self.Phalf = self.low["B"].total()          # P(1/2)

    def P(self, y):
        """P(y) = int_0^y v_B, 0 <= y <= 3/4 (lower extension below 1/2, upper above)."""
        if y < 0 or y > THREEQ:
            raise ValueError("P outside [0,3/4]: %s" % y)
        if y <= HALF:
            return self.low["B"].integral_to(y)
        return self.Phalf + self.up["B"].integral_to(y)

    # ---- the operator (6.3), (6.4), (6.5), used directly ----
    @staticmethod
    def g(i, x):
        return max(Fr(0), G0[i] + G1[i] * x)

    @staticmethod
    def h(i, u):
        return 2 * T[i] + 2 * AA[i] * u

    @staticmethod
    def lims_low(i, x):
        alpha = State.g(i, x)
        beta = min(THREEQ, HALF + T[i] + AA[i] * x)
        return alpha, beta

    @staticmethod
    def parts_up(i, u):
        hh = State.h(i, u)
        G = 2 * State.g(i, u)
        ell = max(Fr(0), min(hh + HALF, G) - hh)
        e = max(hh, G)
        phi = max(e, min(HALF, hh + HALF))
        return ell, e, phi

    def row_low(self, i, x):
        alpha, beta = self.lims_low(i, x)
        if not (0 <= alpha <= beta <= THREEQ):
            raise ValueError("bad lower limits")
        return self.P(beta) - self.P(alpha)

    def row_up(self, i, u):
        ell, e, phi = self.parts_up(i, u)
        if not (0 <= e <= phi <= HALF and ell >= 0):
            raise ValueError("bad upper parts")
        return ell * self.c["A"] + 2 * (self.P(HALF + phi / 2) - self.P(HALF + e / 2))

    def res(self, i, band, s, lam):
        if band == "low":
            return self.row_low(i, s) - lam * self.low[i](s)
        return self.row_up(i, s) - lam * self.up[i](HALF + s)

    def row(self, i, band, s):
        return self.row_low(i, s) if band == "low" else self.row_up(i, s)

    def vval(self, i, band, s):
        return self.low[i](s) if band == "low" else self.up[i](HALF + s)


def affine_through(f, p, q):
    """Return (c0, c1) with f(x) = c0 + c1 x on [p,q], after checking affinity at 5 points."""
    x1, x2 = p + (q - p) / 3, p + 2 * (q - p) / 3
    y1, y2 = f(x1), f(x2)
    c1 = (y2 - y1) / (x2 - x1)
    c0 = y1 - c1 * x1
    for x in (p, p + (q - p) / 2, q, p + (q - p) / 7):
        if f(x) != c0 + c1 * x:
            raise ValueError("function not affine on [%s,%s]" % (p, q))
    return (c0, c1)


def crossings(funcs, lo, hi):
    """All points of the open interval (lo,hi) where two affine functions (c0,c1) with different slopes agree."""
    pts = set()
    for a in range(len(funcs)):
        for b in range(a + 1, len(funcs)):
            (p0, p1), (q0, q1) = funcs[a], funcs[b]
            if p1 != q1:
                x = (q0 - p0) / (p1 - q1)
                if lo < x < hi:
                    pts.add(x)
    return pts


def build_partition(st, i, band, minimal=True):
    """Partition containing Definition 7.2's Pi. With minimal=True, candidate kinks at which
    no ingredient changes are pruned, so that the result should equal Pi itself."""
    allknots = sorted(set(st.low["B"].k) | set(st.up["B"].k))   # knot set of P (= K)
    if band == "low":
        A, B = Fr(0), HALF
        base = [(Fr(0), Fr(0)), (THREEQ, Fr(0)), (HALF + T[i], AA[i])]
        if G1[i] != 0:
            base.append((G0[i], G1[i]))
        ingredients = [lambda x: st.lims_low(i, x)[0], lambda x: st.lims_low(i, x)[1]]
        limit_idx = [0, 1]
        out_knots = [k for k in st.low[i].k]
    else:
        A, B = Fr(0), QUARTER
        base = [(Fr(0), Fr(0)), (HALF, Fr(0)), (2 * T[i], 2 * AA[i]), (2 * T[i] + HALF, 2 * AA[i])]
        if G1[i] != 0:
            base.append((2 * G0[i], 2 * G1[i]))
        ingredients = [lambda u: st.parts_up(i, u)[0],                 # ell
                       lambda u: HALF + st.parts_up(i, u)[1] / 2,      # lower limit
                       lambda u: HALF + st.parts_up(i, u)[2] / 2]      # upper limit
        limit_idx = [1, 2]
        out_knots = [k - HALF for k in st.up[i].k]
    kinks = sorted(crossings(base, A, B))
    pts0 = [A] + kinks + [B]
    forms = []
    for p, q in zip(pts0, pts0[1:]):
        forms.append([affine_through(f, p, q) for f in ingredients])
    # prune kinks where no ingredient changes its affine form
    if minimal:
        keep = [A]
        kept_forms = [forms[0]]
        for idx in range(1, len(pts0) - 1):
            if forms[idx] != kept_forms[-1]:
                keep.append(pts0[idx])
                kept_forms.append(forms[idx])
        keep.append(B)
        pts0, forms = keep, kept_forms
    real_kinks = pts0[1:-1]
    pts = set(pts0)
    # preimages of input knots (Definition 7.2(d))
    for (p, q), fm in zip(zip(pts0, pts0[1:]), forms):
        no_integral = (band == "up" and fm[1] == fm[2])
        if no_integral:
            continue
        for li in limit_idx:
            c0, c1 = fm[li]
            if c1 == 0:
                continue
            ya, yb = c0 + c1 * p, c0 + c1 * q
            ylo, yhi = min(ya, yb), max(ya, yb)
            jlo = bisect_right(allknots, ylo)
            for k in allknots[jlo:]:
                if k >= yhi:
                    break
                x = (k - c0) / c1
                if p < x < q:
                    pts.add(x)
    # output knots (Definition 7.2(c))
    for k in out_knots:
        if A <= k <= B:
            pts.add(k)
    return sorted(pts), real_kinks


def bernstein(q0, qm, q2):
    return 2 * qm - (q0 + q2) / 2


def quad_min(q0, q1, q2):
    """Exact minimum over z in [0,1] of q0(1-z)^2 + 2 q1 z(1-z) + q2 z^2, and the argmin z."""
    A2 = q0 - 2 * q1 + q2
    B1 = 2 * (q1 - q0)
    best, zb = (q0, Fr(0)) if q0 <= q2 else (q2, Fr(1))
    if A2 > 0:
        z = -B1 / (2 * A2)
        if 0 < z < 1:
            val = q0 - B1 * B1 / (4 * A2)
            if val < best:
                best, zb = val, z
    return best, zb


def main(path):
    raw = open(path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    print("witness sha256:", sha, "matches manuscript:", sha == EXPECTED_SHA)
    if sha != EXPECTED_SHA:
        fail("witness hash differs from the manuscript")
    d = json.loads(raw)
    mesh = d["mesh"]
    if mesh != 4800:
        fail("mesh is not 4800")
    if Fr(d["lower_rate"]) != LAM0:
        fail("lower_rate in file differs from 1119/2000")
    types = d["types"]
    if len(types) != 2:
        fail("not two types")
    exp_par = {"A": ["-187/1000", "299/250", "0", "0"], "B": ["-2323/10000", "178/125", "1/42", "-9/50"]}
    low, up, scal = {}, {}, {}
    kl = [Fr(j, mesh) for j in range(0, mesh // 2 + 1)]
    ku = [Fr(j, mesh) for j in range(mesh // 2, 3 * mesh // 4 + 1)]
    allvals = []
    for name, rec in zip(("A", "B"), types):
        par = [Fr(x) for x in rec["parameters"]]
        if par != [Fr(x) for x in exp_par[name]]:
            fail("parameters of type %s differ from (2.1),(2.2)" % name)
        lw, uw = rec["lower"], rec["upper"]
        if len(lw) != 2401 or len(uw) != 1201:
            fail("wrong number of nodal values for type %s" % name)
        for v in lw + uw + [rec["scalar"]]:
            if not (isinstance(v, int) and v > 0):
                fail("non-positive or non-integer entry")
        allvals += lw + uw + [rec["scalar"]]
        low[name] = Spline(kl, lw)
        up[name] = Spline(ku, uw)
        scal[name] = Fr(rec["scalar"])
    print("entries:", len(allvals), "min:", min(allvals), "max:", max(allvals),
          "all in (0,10^14]:", all(0 < v <= 10 ** 14 for v in allvals))
    if not all(0 < v <= 10 ** 14 for v in allvals):
        fail("entry outside (0,10^14]")
    print("scalars: c_A =", scal["A"], " c_B =", scal["B"])
    st = State(low, up, scal)
    lam = LAM0

    # ---- (S) scalar rows ----
    for i in ("A", "B"):
        tot = low[i].total() + up[i].total()
        print("(S) type %s: int v = %s ; excess over lam0*c = %s" % (i, tot, tot - lam * scal[i]))
        if not tot >= lam * scal[i]:
            fail("(S) fails for type %s" % i)

    # ---- (E), (M) on the partition ----
    rng = random.Random(20261128)
    summary = {}
    global_min_coef = None
    global_min_res = None
    min_comparison = None
    min_comparison_where = None
    quarter_fail = 0
    random_fail = 0
    npieces_total = 0
    for i in ("A", "B"):
        for band in ("low", "up"):
            pts, kinks = build_partition(st, i, band, minimal=True)
            cache = {}
            def R(s):
                if s not in cache:
                    cache[s] = st.res(i, band, s, lam)
                return cache[s]
            npieces = len(pts) - 1
            npieces_total += npieces
            neg_mid = 0
            mincoef = None
            minres = None
            for l, r in zip(pts, pts[1:]):
                m = (l + r) / 2
                q0, qm, q2 = R(l), R(m), R(r)
                q1 = bernstein(q0, qm, q2)
                # (E)
                if q0 < 0 or q2 < 0:
                    fail("(E) residual negative at a partition point, type %s band %s near %s" % (i, band, float(l)))
                # (M)
                if not (q1 >= 0 or q1 * q1 <= q0 * q2):
                    fail("(M) fails on [%s,%s] type %s band %s" % (l, r, i, band))
                if q1 < 0:
                    neg_mid += 1
                for c in (q0, q1, q2):
                    if mincoef is None or c < mincoef:
                        mincoef = c
                # exact minimum of the quadratic on the piece (necessary and sufficient test)
                mn, _ = quad_min(q0, q1, q2)
                if mn < 0:
                    fail("residual quadratic negative inside piece [%s,%s]" % (l, r))
                if minres is None or mn < minres:
                    minres = mn
                # consistency of Lemma 7.1: quarter points and one random point must lie on the quadratic
                ql = st.res(i, band, l + (r - l) / 4, lam)
                qr = st.res(i, band, l + 3 * (r - l) / 4, lam)
                if ql != (3 * q0 + 6 * qm - q2) / 8 or qr != (-q0 + 6 * qm + 3 * q2) / 8:
                    quarter_fail += 1
                z = Fr(rng.randint(1, 10 ** 6 - 1), 10 ** 6 + rng.choice([0, 3, 7, 9]))
                qz = st.res(i, band, l + z * (r - l), lam)
                if qz != q0 * (1 - z) ** 2 + 2 * q1 * z * (1 - z) + q2 * z * z:
                    random_fail += 1
                # comparison numbers of Lemma 7.2(ii) for the row itself (Prop. 7.5 cross-check)
                p0, p2 = st.vval(i, band, l), st.vval(i, band, r)
                pm = (p0 + p2) / 2
                w0, wm, w2 = q0 + lam * p0, qm + lam * st.vval(i, band, m), q2 + lam * p2
                w1 = bernstein(w0, wm, w2)
                for cn in (w0 / p0, 2 * w1 / (p0 + p2), w2 / p2):
                    if min_comparison is None or cn < min_comparison:
                        min_comparison = cn
                        min_comparison_where = (i, band, l, r)
            summary[(i, band)] = dict(pieces=npieces, kinks=[str(k) for k in kinks], neg_mid=neg_mid,
                                      min_coef=mincoef, min_res=minres)
            if global_min_coef is None or mincoef < global_min_coef:
                global_min_coef = mincoef
            if global_min_res is None or minres < global_min_res:
                global_min_res = minres
            print("type %s band %-3s: %5d pieces; breakpoints %s; pieces with q1<0: %d; min coef %s (~%.6e); min of residual on band %s (~%.6e)"
                  % (i, band, npieces, [str(k) for k in kinks], neg_mid, mincoef, float(mincoef), minres, float(minres)))
    print("total pieces:", npieces_total)
    print("quarter-point identity failures:", quarter_fail, " random-point failures:", random_fail)
    if quarter_fail or random_fail:
        fail("a row is not one quadratic on some piece")
    print("smallest of all R(pi) and q1:", global_min_coef, "~", float(global_min_coef))
    print("smallest exact minimum of a residual on a piece:", global_min_res, "~", float(global_min_res))
    sr = [ (low[i].total() + up[i].total()) / scal[i] for i in ("A", "B")]
    mc = min([min_comparison] + sr)
    print("smallest comparison number (row/v, Lemma 7.2(ii)) incl. scalar ratios:", mc, "~", float(mc))
    print("   attained on piece:", min_comparison_where[0], min_comparison_where[1],
          str(min_comparison_where[2]), str(min_comparison_where[3]))
    lam0star = Fr(459057877794459901227749, 820459007064394740000000)
    print("   equals manuscript lambda_0^* :", mc == lam0star)
    if mc != lam0star:
        fail("smallest comparison number differs from the manuscript's lambda_0^*")
    print()
    if FAILS:
        print("RESULT: FAIL (%d failures)" % len(FAILS))
        return 1
    print("RESULT: PASS. T Psi0 >= (1119/2000) Psi0 verified on all pieces: (S), (E), (M) hold, and the exact")
    print("minimum of every residual quadratic on every piece is >= 0.")
    return 0


if __name__ == "__main__":
    # optional control mode: verify_lambda0.py <file> --lam p/q  (tests another rate; for negative controls)
    if len(sys.argv) > 3 and sys.argv[2] == "--lam":
        LAM0 = Fr(sys.argv[3])
        print("CONTROL MODE: testing the rate", LAM0, "instead of 1119/2000 (lower_rate check expected to fail)")
    sys.exit(main(sys.argv[1]))
