#!/usr/bin/env python3
"""Referee's DIRECT exact volumes of the blocks S^i_d of MANUSCRIPT.md (Definition 2.1), computed
WITHOUT the volume operator: no use of (6.2)-(6.5), Table 6.1, Lemma 6.1, (N4), the substitution
v = 1/2 + s/2, or any fibre formula. Written before reading Prime's volume-check files.

Method (direct side).
 1. Unfold Definition 2.1 literally into a finite list of convex polytopes inside the unit cube [0,1]^d
    (coordinates = representatives in [0,1) of the torus coordinates). Every clause becomes a case split:
      lower band 0 < x < 1/2 / upper band 1/2 < x < 3/4;
      the doubling 2y in T^{d-1} by binary digits: y_j in [e_j/2, (e_j+1)/2), (2y)_j = 2 y_j - e_j;
      the signed lift s = sbar - k, for EVERY integer k in {-1, 0, 1, 2}, with h_i(u) < s < h_i(u) + 1/2;
      free branch s < 2 g_i(u) with tail in S^A_{d-2} / continuation 2 g_i(u) < s < 1/2 with tail in
      G^B_{d-1}(s/2);
      g_B(p) = max(0, 1/42 - 9p/50) as two cases (1/42 - 9p/50 >= 0, or <= 0).
    All inequalities are linear with rational coefficients. A branch is dropped only when interval
    propagation proves it empty or flat (sound: it removes only sets of measure zero).
 2. Integrate the indicator function of every piece exactly, by two unrelated methods:
    (a) iterated integration along the coordinate chain with exact piecewise polynomials (every
        inequality of a piece involves one coordinate or two consecutive ones: this is CHECKED);
    (b) Lasserre's recursive facet formula for a general polytope {A x <= b} (uses no chain structure).
 3. Faithfulness of the unfolding: random points are in S^i_d by a literal membership test of
    Definition 2.1 if and only if they lie in exactly one piece (never in two).
Comparison side (operator), kept separate: the exact V_{i,d} of check_lowdim.py for d = 3, 4 (hard-coded
below), and a new implementation of the operator on piecewise polynomials for d = 3, 4, 5.
Standard library only; exact Fractions; checks by explicit if-tests.
Usage: python3 -I -B direct_volumes.py [dmax=4] [dlasserre=4] [points=20000]
"""
import sys, random, time, itertools
from bisect import bisect_right
from fractions import Fraction as Fr

HALF, QUARTER, THREEQ, ZERO, ONE = Fr(1, 2), Fr(1, 4), Fr(3, 4), Fr(0), Fr(1)
T = {"A": Fr(-187, 1000), "B": Fr(-2323, 10000)}       # (2.1): t_i
AA = {"A": Fr(299, 250), "B": Fr(178, 125)}           # (2.1): a_i
G0 = {"A": Fr(0), "B": Fr(1, 42)}                     # (2.2): g_i(p) = max(0, G0 + G1 p)
G1 = {"A": Fr(0), "B": Fr(-9, 50)}

FAILS = []
def fail(msg):
    FAILS.append(msg)
    print("FAIL:", msg, flush=True)

# ---------------------------------------------------------------- polynomials (coefficient lists)
def pnorm(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p
def padd(p, q):
    n = max(len(p), len(q))
    return pnorm([(p[k] if k < len(p) else ZERO) + (q[k] if k < len(q) else ZERO) for k in range(n)])
def pneg(p): return [-c for c in p]
def pmul(p, q):
    r = [ZERO] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return pnorm(r)
def pcomp(p, c, m):
    """p(c + m x)"""
    r = [ZERO]
    for coef in reversed(p):
        r = padd(pmul(r, [c, m]), [coef])
    return r
def pint(p): return [ZERO] + [p[k] / (k + 1) for k in range(len(p))]
def peval(p, x):
    r = ZERO
    for coef in reversed(p):
        r = r * x + coef
    return r
def pp_integral(phi):
    tot = ZERO
    for a, b, p in phi:
        P = pint(p)
        tot += peval(P, b) - peval(P, a)
    return tot

class Antider:
    """Psi(y) = integral of phi over (-inf, y], phi a sorted list of disjoint pieces (a, b, poly)."""
    def __init__(self, phi):
        self.pieces = []
        acc = ZERO
        prev = None
        for a, b, p in phi:
            if prev is not None and a > prev:
                self.pieces.append((prev, a, [acc]))
            P = pint(p)
            P = padd(P, [acc - peval(P, a)])
            self.pieces.append((a, b, P))
            acc = peval(P, b)
            prev = b
        self.total = acc
        self.lo = self.pieces[0][0] if self.pieces else ZERO
        self.hi = self.pieces[-1][1] if self.pieces else ZERO
        self.starts = [a for a, _, _ in self.pieces]
        bs = set()
        for a, b, _ in self.pieces:
            bs.add(a); bs.add(b)
        self.breaks = sorted(bs)
    def poly_at(self, y):
        if not self.pieces or y <= self.lo:
            return [ZERO]
        if y >= self.hi:
            return [self.total]
        k = bisect_right(self.starts, y) - 1
        a, b, P = self.pieces[k]
        if not (a <= y <= b):
            raise ValueError("antiderivative lookup")
        return P

def crossings(funcs, lo, hi):
    pts = set()
    for (c1, m1), (c2, m2) in itertools.combinations(funcs, 2):
        if m1 != m2:
            x = (c2 - c1) / (m1 - m2)
            if lo < x < hi:
                pts.add(x)
    return pts

def integrate_between(psi, Ls, Us, lo, hi):
    """x -> integral of phi over [max_L L(x), min_U U(x)] on [lo, hi], as pieces (a, b, poly in x);
    L, U affine (c, m) meaning c + m x; zero where the interval is empty."""
    out = []
    pts = sorted({lo, hi} | crossings(Ls + Us, lo, hi))
    for p, q in zip(pts, pts[1:]):
        mid = (p + q) / 2
        Ls_ = max(Ls, key=lambda f: f[0] + f[1] * mid)
        Us_ = min(Us, key=lambda f: f[0] + f[1] * mid)
        if Us_[0] + Us_[1] * mid <= Ls_[0] + Ls_[1] * mid:
            continue
        sub = {p, q}
        for c, m in (Us_, Ls_):
            if m != 0:
                for B in psi.breaks:
                    x = (B - c) / m
                    if p < x < q:
                        sub.add(x)
        sub = sorted(sub)
        for a, b in zip(sub, sub[1:]):
            md = (a + b) / 2
            pu = pcomp(psi.poly_at(Us_[0] + Us_[1] * md), Us_[0], Us_[1])
            pl = pcomp(psi.poly_at(Ls_[0] + Ls_[1] * md), Ls_[0], Ls_[1])
            out.append((a, b, padd(pu, pneg(pl))))
    return out

# ---------------------------------------------------------------- affine forms in X_0..X_{D-1}
def aconst(D, c): return (Fr(c),) + (ZERO,) * D
def avar(D, j):
    t = [ZERO] * (D + 1); t[j + 1] = ONE
    return tuple(t)
def asub(p, q): return tuple(a - b for a, b in zip(p, q))
def ascale(p, c): return tuple(a * c for a in p)
def aplus(p, c): return (p[0] + c,) + tuple(p[1:])
def ge(p, q): return asub(p, q)          # closure of p > q, stored as expression >= 0
def le(p, q): return asub(q, p)

def propagate(cons, D):
    """Interval propagation over the box [0,1]^D. Returns (lo, hi) or None if provably empty or flat."""
    lo = [ZERO] * D; hi = [ONE] * D
    for _ in range(6):
        changed = False
        for e in cons:
            vs = [j for j in range(D) if e[j + 1] != 0]
            if not vs:
                if e[0] < 0:
                    return None
                continue
            for j in vs:
                rest = ZERO
                for k in vs:
                    if k != j:
                        ck = e[k + 1]
                        rest += ck * hi[k] if ck > 0 else ck * lo[k]
                bound = (-e[0] - rest) / e[j + 1]
                if e[j + 1] > 0:
                    if bound > lo[j]:
                        lo[j] = bound; changed = True
                else:
                    if bound < hi[j]:
                        hi[j] = bound; changed = True
                if lo[j] >= hi[j]:
                    return None
        if not changed:
            break
    return lo, hi

# ---------------------------------------------------------------- literal unfolding of Definition 2.1
def gate_cases(i, par, D):
    """g_i(par) = max(0, G0 + G1 par) as a list of (region constraints, g as an affine form)."""
    if G0[i] == 0 and G1[i] == 0:
        return [([], aconst(D, 0))]
    lin = aplus(ascale(par, G1[i]), G0[i])
    return [([lin], lin), ([ascale(lin, -1)], aconst(D, 0))]

def unfold(i, d):
    D = d
    X = [avar(D, j) for j in range(D)]
    box = []
    for j in range(D):
        box.append(X[j]); box.append(asub(aconst(D, 1), X[j]))
    out = []
    stats = {"nodes": 0, "pruned": 0}

    def block(i, d, co, cons, path):
        stats["nodes"] += 1
        if propagate(cons, D) is None:
            stats["pruned"] += 1; return
        if d <= 2:
            c = list(cons)
            for t in co:
                c += [ge(t, aconst(D, 0)), le(t, aconst(D, HALF))]
            bb = propagate(c, D)
            if bb is None:
                stats["pruned"] += 1; return
            out.append((path + "S%d" % d, c, bb)); return
        x, y = co[0], co[1:]
        # (L) lower branch: 0 < x < 1/2, y in S^B_{d-1}, g_i(x) < y_1 < 1/2 + f_i(x)
        for gi, (reg, g) in enumerate(gate_cases(i, x, D)):
            c = cons + [ge(x, aconst(D, 0)), le(x, aconst(D, HALF))] + reg + \
                [ge(y[0], g), le(y[0], aplus(ascale(x, AA[i]), HALF + T[i]))]
            block("B", d - 1, y, c, path + "L%s%d>" % (i, gi))
        # (U) upper branch: 1/2 < x < 3/4 and 2y in G^i_d(x - 1/2)
        u = aplus(x, -HALF)
        for eps in itertools.product((0, 1), repeat=d - 1):
            c = cons + [ge(x, aconst(D, HALF)), le(x, aconst(D, THREEQ))]
            Y = []
            for yj, e in zip(y, eps):
                c += [ge(yj, aconst(D, Fr(e, 2))), le(yj, aconst(D, Fr(e + 1, 2)))]
                Y.append(aplus(ascale(yj, 2), -e))
            angular(i, d, u, Y, c, path + "U%s%s>" % (i, "".join(map(str, eps))))

    def angular(i, d, u, Y, cons, path):
        stats["nodes"] += 1
        if d == 2:
            return                                   # G^i_2(u) is empty
        if propagate(cons, D) is None:
            stats["pruned"] += 1; return
        sbar, z = Y[0], Y[1:]
        h = aplus(ascale(u, 2 * AA[i]), 2 * T[i])   # h_i(u) = 2 f_i(u)
        for k in (-1, 0, 1, 2):                      # every integer shift that could matter
            s = aplus(sbar, -k)
            win = [ge(s, h), le(s, aplus(h, HALF))]
            for gi, (reg, g) in enumerate(gate_cases(i, u, D)):
                G2 = ascale(g, 2)
                base = cons + win + reg
                block("A", d - 2, z, base + [le(s, G2)], path + "k%d,g%d,F>" % (k, gi))
                angular("B", d - 1, ascale(s, HALF), z, base + [ge(s, G2), le(s, aconst(D, HALF))],
                        path + "k%d,g%d,C>" % (k, gi))

    block(i, d, X, box, "")
    return out, stats

# ---------------------------------------------------------------- volume method (a): chain integration
class NotChain(Exception):
    pass

def chain_volume(cons, D):
    one = [[] for _ in range(D)]
    two = [[] for _ in range(max(D - 1, 0))]
    for e in cons:
        vs = [j for j in range(D) if e[j + 1] != 0]
        if not vs:
            if e[0] < 0:
                return ZERO
            continue
        if len(vs) == 1:
            one[vs[0]].append((e[0], e[vs[0] + 1]))
        elif len(vs) == 2 and vs[1] == vs[0] + 1:
            two[vs[0]].append((e[0], e[vs[0] + 1], e[vs[1] + 1]))
        else:
            raise NotChain(str(vs))
    I = []
    for j in range(D):
        lo, hi = ZERO, ONE
        for c0, a in one[j]:
            x = -c0 / a
            if a > 0: lo = max(lo, x)
            else: hi = min(hi, x)
        if lo >= hi:
            return ZERO
        I.append((lo, hi))
    if D == 1:
        return I[0][1] - I[0][0]
    phi = [(I[D - 1][0], I[D - 1][1], [ONE])]
    for j in range(D - 2, -1, -1):
        psi = Antider(phi)
        Ls = [(I[j + 1][0], ZERO)]
        Us = [(I[j + 1][1], ZERO)]
        for c0, a, b in two[j]:
            (Ls if b > 0 else Us).append((-c0 / b, -a / b))
        phi = integrate_between(psi, Ls, Us, I[j][0], I[j][1])
        if not phi:
            return ZERO
    return pp_integral(phi)

# ---------------------------------------------------------------- volume method (b): Lasserre
def lasserre(rows, n, memo):
    norm = set()
    for a, b in rows:
        nz = [k for k in range(n) if a[k] != 0]
        if not nz:
            if b < 0:
                return ZERO
            continue
        s = abs(a[nz[0]])
        norm.add((tuple(x / s for x in a), b / s))
    rows = sorted(norm)
    key = (n, tuple(rows))
    if key in memo:
        return memo[key]
    if n == 1:
        lo = hi = None
        for (a,), b in rows:
            if a > 0: hi = b / a if hi is None else min(hi, b / a)
            else: lo = b / a if lo is None else max(lo, b / a)
        if lo is None or hi is None:
            raise ValueError("unbounded")
        v = max(ZERO, hi - lo)
    else:
        tot = ZERO
        for i, (a, b) in enumerate(rows):
            if b == 0:
                continue
            j = max(range(n), key=lambda k: abs(a[k]))
            aj = a[j]
            new = []
            for r, (c, e) in enumerate(rows):
                if r == i:
                    continue
                cj = c[j]
                new.append((tuple(c[k] - cj * a[k] / aj for k in range(n) if k != j), e - cj * b / aj))
            tot += b / abs(aj) * lasserre(new, n - 1, memo)
        v = tot / n
    memo[key] = v
    return v

def lasserre_volume(cons, D):
    rows = [(tuple(-e[j + 1] for j in range(D)), e[0]) for e in cons]
    return lasserre(rows, D, {})

# ---------------------------------------------------------------- literal membership (floats), for step 3
tf = {k: float(v) for k, v in T.items()}; af = {k: float(v) for k, v in AA.items()}
g0f = {k: float(v) for k, v in G0.items()}; g1f = {k: float(v) for k, v in G1.items()}
def gfl(i, x): return max(0.0, g0f[i] + g1f[i] * x)
def in_S(i, d, X):
    if d == 1: return 0 < X[0] < 0.5
    if d == 2: return 0 < X[0] < 0.5 and 0 < X[1] < 0.5
    x, y = X[0], X[1:]
    if 0 < x < 0.5:
        return in_S("B", d - 1, y) and gfl(i, x) < y[0] < 0.5 + tf[i] + af[i] * x
    if 0.5 < x < 0.75:
        return in_G(i, d, x - 0.5, tuple((2 * c) % 1.0 for c in y))
    return False
def in_G(i, d, u, Y):
    if d == 2: return False
    h = 2 * tf[i] + 2 * af[i] * u
    s = h + ((Y[0] - h) % 1.0)
    if not (h < s < h + 0.5): return False
    G = 2 * gfl(i, u)
    if s < G: return in_S("A", d - 2, Y[1:])
    if G < s < 0.5: return in_G("B", d - 1, s / 2, Y[1:])
    return False

# ---------------------------------------------------------------- comparison side: the operator
def operator_volumes(dmax):
    """Operator (6.2)-(6.5) on piecewise polynomials; returns {(i, d): V_{i,d}} for d <= dmax."""
    V = {}
    b = {i: [(ZERO, HALF, [HALF])] for i in "AB"}       # b_{i,2}
    c = {i: HALF for i in "AB"}                         # V_{i,1}
    for i in "AB":
        V[(i, 1)] = HALF; V[(i, 2)] = pp_integral(b[i])
    for d in range(3, dmax + 1):
        psi = Antider(sorted(b["B"]))
        cA = c["A"]
        newb = {}
        for i in "AB":
            rows = []
            alpha_c = [(ZERO, ZERO), (G0[i], G1[i])]
            beta_c = [(THREEQ, ZERO), (HALF + T[i], AA[i])]
            pts = sorted({ZERO, HALF} | crossings(alpha_c, ZERO, HALF) | crossings(beta_c, ZERO, HALF))
            for p, q in zip(pts, pts[1:]):
                m = (p + q) / 2
                al = max(alpha_c, key=lambda f: f[0] + f[1] * m)
                be = min(beta_c, key=lambda f: f[0] + f[1] * m)
                rows += integrate_between(psi, [al], [be], p, q)
            base = [(ZERO, ZERO), (HALF, ZERO), (2 * T[i], 2 * AA[i]), (2 * T[i] + HALF, 2 * AA[i]), (2 * G0[i], 2 * G1[i])]
            pts = sorted({ZERO, QUARTER} | crossings(base, ZERO, QUARTER))
            for p, q in zip(pts, pts[1:]):
                m = (p + q) / 2
                val = lambda f: f[0] + f[1] * m
                hh = (2 * T[i], 2 * AA[i]); hp = (2 * T[i] + HALF, 2 * AA[i])
                G = max([(ZERO, ZERO), (2 * G0[i], 2 * G1[i])], key=val)
                mn = min([hp, G], key=val)
                ell = max([(ZERO, ZERO), (mn[0] - hh[0], mn[1] - hh[1])], key=val)
                e = max([hh, G], key=val)
                phi_ = max([e, min([(HALF, ZERO), hp], key=val)], key=val)
                integ = []
                if e != phi_:
                    integ = integrate_between(psi, [(HALF + e[0] / 2, e[1] / 2)], [(HALF + phi_[0] / 2, phi_[1] / 2)], p, q)
                sub = sorted({p, q} | {a for a, _, _ in integ} | {bb for _, bb, _ in integ})
                for a, bb in zip(sub, sub[1:]):
                    md = (a + bb) / 2
                    poly = [ell[0] * cA, ell[1] * cA]
                    for a2, b2, p2 in integ:
                        if a2 <= md <= b2:
                            poly = padd(poly, [2 * x for x in p2])
                    rows.append((HALF + a, HALF + bb, pcomp(poly, -HALF, ONE)))
            newb[i] = sorted(rows)
        c = {i: pp_integral(b[i]) for i in "AB"}
        b = newb
        for i in "AB":
            V[(i, d)] = pp_integral(b[i])
    return V

# exact operator values from check_lowdim.py (Spline-based code), for d = 3, 4
OPV = {("A", 3): Fr(632969, 4784000), ("B", 3): Fr(122611574611889, 906557702400000),
       ("A", 4): Fr(3914657880898306823893399, 52238990958003682560000000),
       ("B", 4): Fr(2087837663873756164234231931, 27766783297075536000000000000)}

def self_tests():
    D = 4
    X = [avar(D, j) for j in range(D)]
    cube = []
    for j in range(D):
        cube += [X[j], asub(aconst(D, 1), X[j])]
    # simplex 0 <= x_0 <= x_1 <= x_2 <= x_3 <= 1 : volume 1/24
    simp = cube + [asub(X[1], X[0]), asub(X[2], X[1]), asub(X[3], X[2])]
    tests = [("unit cube", cube, Fr(1)), ("chain simplex", simp, Fr(1, 24))]
    ok = True
    for name, cons, expv in tests:
        a, b = chain_volume(cons, D), lasserre_volume(cons, D)
        print("self-test %-14s chain %s lasserre %s expected %s" % (name, a, b, expv))
        ok &= (a == expv == b)
    rng = random.Random(5)
    agree = 0
    for _ in range(60):
        cons = list(cube)
        for j in range(D - 1):
            for _ in range(rng.randint(1, 3)):
                c0 = Fr(rng.randint(-40, 40), rng.randint(1, 30))
                a1 = Fr(rng.randint(-9, 9), rng.randint(1, 7)) or ONE
                b1 = Fr(rng.randint(-9, 9), rng.randint(1, 7)) or -ONE
                e = [ZERO] * (D + 1); e[0] = c0; e[j + 1] = a1; e[j + 2] = b1
                cons.append(tuple(e))
        if chain_volume(cons, D) == lasserre_volume(cons, D):
            agree += 1
    print("self-test random chain polytopes in dimension 4: chain = Lasserre on %d of 60" % agree)
    ok &= (agree == 60)
    if not ok:
        fail("volume engines disagree on self-tests")

def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    dlas = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    npts = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    t0 = time.process_time()
    self_tests()
    print("[cpu %.1fs]" % (time.process_time() - t0), flush=True)
    opv = operator_volumes(dmax)
    for key in sorted(OPV):
        if key[1] <= dmax and opv[key] != OPV[key]:
            fail("new operator code differs from check_lowdim at %s" % (key,))
    print("operator (new piecewise-polynomial code) reproduces check_lowdim's exact V for d = 3, 4:",
          all(opv[k] == OPV[k] for k in OPV if k[1] <= dmax))
    print("[cpu %.1fs]" % (time.process_time() - t0), flush=True)
    rng = random.Random(20261128)
    results = {}
    for d in range(1, dmax + 1):
        for i in "AB":
            pieces, st = unfold(i, d)
            # (3) faithfulness of the unfolding on random points (floats; boundaries have measure zero)
            fl = [([tuple(float(x) for x in e) for e in cons], [float(v) for v in bb[0]], [float(v) for v in bb[1]])
                  for _, cons, bb in pieces]
            n = npts if d <= 4 else max(2000, npts // 5)
            inside = bad = 0
            for _ in range(n):
                P = [rng.random() for _ in range(d)]
                cnt = 0
                for cons, lo, hi in fl:
                    if any(P[j] < lo[j] or P[j] > hi[j] for j in range(d)):
                        continue
                    if all(e[0] + sum(e[j + 1] * P[j] for j in range(d)) > 0 for e in cons):
                        cnt += 1
                mem = in_S(i, d, P)
                inside += mem
                if cnt > 1 or (cnt == 1) != mem:
                    bad += 1
            if bad:
                fail("unfolding differs from Definition 2.1 on %d random points (d=%d, %s)" % (bad, d, i))
            # (2a) exact volume by chain integration
            vol = ZERO; nonzero = 0; kneg = 0
            per = []
            for path, cons, bb in pieces:
                v = chain_volume(cons, d)
                per.append(v)
                vol += v
                if v:
                    nonzero += 1
                    if "k-1" in path or "k2" in path:
                        kneg += 1
            line = ("d=%d type %s: %4d pieces (%d with positive volume; tree nodes %d, pruned %d); random points %d "
                    "(%d inside), unfolding mismatches %d; pieces with k = -1 or 2 and positive volume: %d"
                    % (d, i, len(pieces), nonzero, st["nodes"], st["pruned"], n, inside, bad, kneg))
            print(line, flush=True)
            # (2b) Lasserre, piece by piece
            if d <= dlas:
                lv = ZERO; mism = 0
                for (path, cons, bb), v in zip(pieces, per):
                    w = lasserre_volume(cons, d)
                    lv += w
                    if w != v:
                        mism += 1
                print("      Lasserre on every piece: total %s ; pieces where Lasserre != chain: %d" % (
                    "equal to chain" if lv == vol else "DIFFERENT " + str(lv), mism), flush=True)
                if mism or lv != vol:
                    fail("Lasserre and chain integration disagree at d=%d type %s" % (d, i))
            results[(i, d)] = vol
            op = opv.get((i, d))
            same = (vol == op)
            print("      DIRECT V_%s,%d = %s ~ %.15f" % (i, d, vol, float(vol)))
            print("      operator     = %s ; EXACTLY EQUAL: %s ; difference %s   [cpu %.1fs]"
                  % (op, same, vol - op, time.process_time() - t0), flush=True)
            if not same:
                fail("direct volume differs from the operator at d=%d type %s" % (d, i))
    print()
    print("RESULT:", "FAIL (%d)" % len(FAILS) if FAILS else
          "PASS: direct exact volumes from Definition 2.1 equal the operator's V_{i,d} exactly for d = 1..%d, both types" % dmax)
    return 1 if FAILS else 0

if __name__ == "__main__":
    sys.exit(main())
