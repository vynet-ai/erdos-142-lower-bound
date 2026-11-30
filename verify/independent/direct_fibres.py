#!/usr/bin/env python3
"""Referee's pointwise check of Lemma 6.1: the fibre function b_{i,d}(x) = |{y : (x,y) in S^i_d}|
computed DIRECTLY (slice of the unfolded polytopes of direct_volumes.py at X_0 = x, exact (d-1)-volume by
chain integration in the original coordinates) against the operator's exact b_{i,d}(x) (piecewise
polynomial from (6.2)-(6.5), code in direct_volumes.py). Points: every region of Table 6.1 is hit, with
points just beside each breakpoint, plus seeded random rationals. Exact Fractions.
Usage: python3 -I -B direct_fibres.py [dmax=5] [random points per band=12]"""
import os, sys, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import direct_volumes as dv
from fractions import Fraction as Fr

HALF, QUARTER, ZERO, ONE = Fr(1, 2), Fr(1, 4), Fr(0), Fr(1)

def operator_fibres(dmax):
    """Same loop as dv.operator_volumes, keeping b_{i,d} as piecewise polynomials on [0,3/4]."""
    out = {}
    b = {i: [(ZERO, HALF, [HALF])] for i in "AB"}
    c = {i: HALF for i in "AB"}
    out[2] = {i: list(b[i]) for i in "AB"}
    T, AA, G0, G1 = dv.T, dv.AA, dv.G0, dv.G1
    for d in range(3, dmax + 1):
        psi = dv.Antider(sorted(b["B"]))
        cA = c["A"]
        newb = {}
        for i in "AB":
            rows = []
            alpha_c = [(ZERO, ZERO), (G0[i], G1[i])]
            beta_c = [(dv.THREEQ, ZERO), (HALF + T[i], AA[i])]
            pts = sorted({ZERO, HALF} | dv.crossings(alpha_c, ZERO, HALF) | dv.crossings(beta_c, ZERO, HALF))
            for p, q in zip(pts, pts[1:]):
                m = (p + q) / 2
                al = max(alpha_c, key=lambda f: f[0] + f[1] * m)
                be = min(beta_c, key=lambda f: f[0] + f[1] * m)
                rows += dv.integrate_between(psi, [al], [be], p, q)
            base = [(ZERO, ZERO), (HALF, ZERO), (2 * T[i], 2 * AA[i]), (2 * T[i] + HALF, 2 * AA[i]), (2 * G0[i], 2 * G1[i])]
            pts = sorted({ZERO, QUARTER} | dv.crossings(base, ZERO, QUARTER))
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
                    integ = dv.integrate_between(psi, [(HALF + e[0] / 2, e[1] / 2)], [(HALF + phi_[0] / 2, phi_[1] / 2)], p, q)
                sub = sorted({p, q} | {a for a, _, _ in integ} | {bb for _, bb, _ in integ})
                for a, bb in zip(sub, sub[1:]):
                    md = (a + bb) / 2
                    poly = [ell[0] * cA, ell[1] * cA]
                    for a2, b2, p2 in integ:
                        if a2 <= md <= b2:
                            poly = dv.padd(poly, [2 * x for x in p2])
                    rows.append((HALF + a, HALF + bb, dv.pcomp(poly, -HALF, ONE)))
            newb[i] = sorted(rows)
        c = {i: dv.pp_integral(b[i]) for i in "AB"}
        b = newb
        out[d] = {i: list(b[i]) for i in "AB"}
    return out

def pp_eval(pieces, x):
    """Value at x of a piecewise polynomial; x must be interior to a piece (generic points)."""
    hits = [p for a, b, p in pieces if a < x < b]
    if len(hits) > 1:
        raise ValueError("overlapping pieces")
    return dv.peval(hits[0], x) if hits else ZERO

def direct_fibre(pieces, d, x0):
    tot = ZERO
    for path, cons, bb in pieces:
        if not (bb[0][0] <= x0 <= bb[1][0]):
            continue
        new = [(e[0] + e[1] * x0,) + tuple(e[2:]) for e in cons]   # substitute X_0 = x0
        tot += dv.chain_volume(new, d - 1)
    return tot

def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    nrand = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    t0 = time.process_time()
    opf = operator_fibres(dmax)
    eps = Fr(1, 100003)
    lowbreaks = [Fr(19, 52), Fr(25, 189), Fr(4823, 14240), Fr(187, 1196), Fr(2323, 14240)]
    upbreaks = [Fr(187, 1196), Fr(1283, 336840), Fr(25, 189), Fr(2323, 14240), Fr(53783, 336840), Fr(1, 8), Fr(4, 25)]
    rng = random.Random(1128)
    bad = 0; total = 0
    for d in range(3, dmax + 1):
        for i in "AB":
            pieces, _ = dv.unfold(i, d)
            xs = [Fr(1, 997), HALF - Fr(1, 991)] + [b + s * eps for b in lowbreaks for s in (-1, 1)]
            xs += [Fr(rng.randint(1, 49999), 100000) for _ in range(nrand)]
            us = [Fr(1, 997), QUARTER - Fr(1, 991)] + [b + s * eps for b in upbreaks for s in (-1, 1)]
            us += [Fr(rng.randint(1, 24999), 100000) for _ in range(nrand)]
            pts = [x for x in xs if 0 < x < HALF] + [HALF + u for u in us if 0 < u < QUARTER]
            worst = ZERO; nb = 0
            for x0 in pts:
                dfib = direct_fibre(pieces, d, x0)
                ofib = pp_eval(opf[d][i], x0)
                total += 1
                if dfib != ofib:
                    bad += 1; nb += 1
                    print("MISMATCH d=%d %s x=%s direct %s operator %s" % (d, i, x0, dfib, ofib))
            print("d=%d type %s: %d points (lower and upper band), exact mismatches %d   [cpu %.1fs]"
                  % (d, i, len(pts), nb, time.process_time() - t0), flush=True)
    print("RESULT:", "PASS: b_{i,d}(x) direct == operator at all %d points" % total if bad == 0
          else "FAIL: %d of %d points differ" % (bad, total))
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())
