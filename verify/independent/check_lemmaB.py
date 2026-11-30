#!/usr/bin/env python3
"""Referee's randomized exact test of Lemma 4.2 (B3) and of Corollary 3.2. Evidence only, not a proof.
Implements Definition 2.1, the trimmed sets and energies of Section 4.2 and the constants (4.1)-(4.5)
from the manuscript text, in exact rational arithmetic (random floats are converted exactly).
For random pairs X1, X3 of the trimmed block, every one of the 2^d midpoints X2 with 2 X2 = X1 + X3
that lies in the trimmed block gives a torus 3-progression; (B3) is tested on it, and k = x1+x3-2x2
is recorded (k = -1 would contradict Corollary 3.2). Degenerate triples (X1, X1 + e/2, X1) are also tested.
Usage: python3 -I -B check_lemmaB.py <pairs per case> <seed> [upper]
(with 'upper', both endpoints are drawn from the upper band, to exercise (G3) and the gate seam)"""
import sys, random, itertools
from fractions import Fraction as Fr
HALF, QUARTER, THREEQ = Fr(1, 2), Fr(1, 4), Fr(3, 4)
T = {"A": Fr(-187, 1000), "B": Fr(-2323, 10000)}
AA = {"A": Fr(299, 250), "B": Fr(178, 125)}
G0 = {"A": Fr(0), "B": Fr(1, 42)}
G1 = {"A": Fr(0), "B": Fr(-9, 50)}
def g(i, x): return max(Fr(0), G0[i] + G1[i] * x)
def f(i, x): return T[i] + AA[i] * x
def h(i, u): return 2 * f(i, u)
def frac(q): return q - (q.numerator // q.denominator)

def constants(dmax, rho):
    M = {1: 1, 2: 1}; MG = {2: 1}; c = {1: HALF, 2: HALF}; cG = {2: Fr(1)}
    R = {1: QUARTER, 2: HALF}; RG = {2: Fr(0)}; L = {}; Lp = {}; r = {}; rG = {}
    for d in range(3, dmax + 1):
        MG[d] = max(M[d - 2], MG[d - 1]); M[d] = max(M[d - 1], 2 * MG[d])
        cG[d] = min(Fr(4, d), Fr(1, 1 + 10 * MG[d] ** 2), c[d - 2] * Fr(M[d - 2], MG[d]) ** 2, cG[d - 1] * Fr(MG[d - 1], MG[d]) ** 2)
        c[d] = min(Fr(4, d), Fr(1, M[d] ** 2), c[d - 1] * Fr(M[d - 1], M[d]) ** 2, cG[d] * Fr(2 * MG[d], M[d]) ** 2)
        rG[d] = max(R[d - 2], RG[d - 1]); L[d] = 6 * (1 + 2 * rG[d]) / rho ** 2; RG[d] = Fr(5, 16) * L[d] + rG[d]
        r[d] = max(R[d - 1], RG[d]); Lp[d] = (1 + 2 * r[d]) / (2 * rho ** 2); R[d] = Fr(9, 16) * Lp[d] + r[d]
    return dict(M=M, MG=MG, c=c, cG=cG, R=R, RG=RG, L=L, Lp=Lp)

class Model:
    def __init__(self, rho, dmax):
        self.rho = rho; self.K = constants(dmax, rho)
    # untrimmed membership, Definition 2.1 (X: tuple of reps in [0,1))
    def inS(self, i, d, X):
        if d == 1: return 0 < X[0] < HALF
        if d == 2: return 0 < X[0] < HALF and 0 < X[1] < HALF
        x, y = X[0], X[1:]
        if 0 < x < HALF: return self.inS("B", d - 1, y) and g(i, x) < y[0] < HALF + f(i, x)
        if HALF < x < THREEQ: return self.inG(i, d, x - HALF, tuple(frac(2 * t) for t in y))
        return False
    def lift(self, i, u, sbar):
        hh = h(i, u); s = hh + frac(sbar - hh)
        return s if hh < s < hh + HALF else None
    def inG(self, i, d, u, Y):
        if d == 2: return False
        s = self.lift(i, u, Y[0])
        if s is None: return False
        G = 2 * g(i, u)
        if s < G: return self.inS("A", d - 2, Y[1:])
        if G < s < HALF: return self.inG("B", d - 1, s / 2, Y[1:])
        return False
    # trimmed sets and energies, Section 4.2. Return None if outside the trimmed set.
    def E(self, i, d, X):
        if d <= 2:
            return sum(t * t for t in X) if all(0 < t < HALF for t in X) else None
        if not self.inS(i, d, X): return None
        x, y = X[0], X[1:]; rho = self.rho; Lp = self.K["Lp"][d]
        if x < HALF - rho:
            inner = self.E("B", d - 1, y)
            return None if inner is None else Lp * x * x + inner
        if x > HALF + rho:
            inner = self.F(i, d, x - HALF, tuple(frac(2 * t) for t in y))
            return None if inner is None else Lp * x * x + inner
        return None
    def F(self, i, d, u, Y):
        if d == 2: return None
        s = self.lift(i, u, Y[0])
        if s is None: return None
        p = s - h(i, u); sig = s - 2 * g(i, u); rho = self.rho; Ld = self.K["L"][d]
        if sig < -rho:
            inner = self.E("A", d - 2, Y[1:])
        elif sig > rho and s < HALF:
            inner = self.F("B", d - 1, s / 2, Y[1:])
        else:
            return None
        return None if inner is None else Ld * (u * u + p * p) + inner

def tnorm2(V):
    tot = Fr(0)
    for v in V:
        w = frac(v); w = min(w, 1 - w); tot += w * w
    return tot

def main(npairs, seed, upper_only=False):
    rng = random.Random(seed)
    worst = None; bad = 0; total = 0
    for d, rho in ((3, Fr(1, 20)), (4, Fr(1, 20)), (5, Fr(1, 25))):
        mdl = Model(rho, d); K = mdl.K
        cd, Md = K["c"][d], K["M"][d]
        print("d=%d rho=%s: M_d=%d c_d=%s c^G_d=%s R_d~%.3e" % (d, rho, Md, cd, K["cG"][d], float(K["R"][d])))
        for i in "AB":
            pts = []
            while len(pts) < npairs * 2:
                X = tuple(Fr(rng.random()) for _ in range(d))
                if upper_only and X[0] < HALF: continue
                e = mdl.E(i, d, X)
                if e is not None: pts.append((X, e))
            counts = {"k=+1": 0, "k=0 mixed": 0, "k=0 lower": 0, "k=0 upper": 0, "k=-1": 0, "degenerate": 0}
            for n in range(npairs):
                (X1, e1), (X3, e3) = pts[2 * n], pts[2 * n + 1]
                for eps in itertools.product((0, 1), repeat=d):
                    X2 = tuple(frac((a + b) / 2 + HALF * s) for a, b, s in zip(X1, X3, eps))
                    e2 = mdl.E(i, d, X2)
                    if e2 is None: continue
                    k = X1[0] + X3[0] - 2 * X2[0]
                    if k == 1: counts["k=+1"] += 1
                    elif k == -1: counts["k=-1"] += 1
                    elif (X1[0] < HALF) != (X3[0] < HALF): counts["k=0 mixed"] += 1
                    elif X1[0] < HALF: counts["k=0 lower"] += 1
                    else: counts["k=0 upper"] += 1
                    lhs = e1 + e3 - 2 * e2
                    rhs = cd * tnorm2([Md * (b - a) for a, b in zip(X1, X3)])
                    total += 1
                    if lhs < rhs: bad += 1
                    slack = lhs - rhs
                    if worst is None or slack < worst: worst = slack
                # degenerate triples (X1, X1 + eps/2, X1)
                for eps in itertools.product((0, 1), repeat=d):
                    if not any(eps): continue
                    X2 = tuple(frac(a + HALF * s) for a, s in zip(X1, eps))
                    e2 = mdl.E(i, d, X2)
                    if e2 is None: continue
                    counts["degenerate"] += 1; total += 1
                    # (B3) for (X1,X2,X1) and for (X2,X1,X2) together force E(X1) = E(X2)
                    if e1 != e2: bad += 1
            print("   type %s: %s" % (i, counts))
            if counts["k=-1"]: bad += counts["k=-1"]
    print("progressions tested: %d ; failures of (B3) or upward carries: %d ; smallest slack lhs-rhs: %s" % (total, bad, float(worst)))
    print("RESULT:", "PASS" if bad == 0 else "FAIL")
    return 0 if bad == 0 else 1

if __name__ == "__main__":
    sys.exit(main(int(sys.argv[1]), int(sys.argv[2]), len(sys.argv) > 3 and sys.argv[3] == "upper"))
