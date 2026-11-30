#!/usr/bin/env python3
"""Power test for the direct-volume check: plausible transcription errors in the operator (6.3)-(6.5)
must make the operator's V_{i,d} or b_{i,d}(x) differ from the DIRECT values of direct_volumes.py.
Also prints sample direct and operator fibre values, to show the agreement is not vacuous.
Compares at d <= 4, then at d = 5 (the free-branch mutation cannot show at d <= 4, because c_A = c_B there).
Exit status 0 only if all five mutations are detected and the unmutated operator equals the direct values.
Usage: python3 -I -B operator_mutations.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import direct_volumes as dv
import direct_fibres as df
from fractions import Fraction as Fr
HALF, QUARTER, ZERO, ONE = Fr(1, 2), Fr(1, 4), Fr(0), Fr(1)

def op_vol(dmax, mut):
    """Operator volumes with one deliberate change 'mut' (None = the manuscript's operator)."""
    V = {}
    b = {i: [(ZERO, HALF, [HALF])] for i in "AB"}
    c = {i: HALF for i in "AB"}
    T, AA, G0, G1 = dv.T, dv.AA, dv.G0, dv.G1
    for d in range(3, dmax + 1):
        src_low = "A" if mut == "lower rows integrate b_A" else "B"
        psiL = dv.Antider(sorted(b[src_low]))
        psi = dv.Antider(sorted(b["B"]))
        cfree = c["B"] if mut == "free branch uses c_B" else c["A"]
        factor = ONE if mut == "continuation factor 1 instead of 2" else 2 * ONE
        gate_mult = ONE if mut == "gate not doubled in (6.5)" else 2 * ONE
        newb = {}
        for i in "AB":
            rows = []
            alpha_c = [(ZERO, ZERO), (G0[i], G1[i])]
            top = HALF + T[i] + (Fr(1, 100) if mut == "lower clip 1/2+f_i raised by 1/100" else 0)
            beta_c = [(dv.THREEQ, ZERO), (top, AA[i])]
            pts = sorted({ZERO, HALF} | dv.crossings(alpha_c, ZERO, HALF) | dv.crossings(beta_c, ZERO, HALF))
            for p, q in zip(pts, pts[1:]):
                m = (p + q) / 2
                al = max(alpha_c, key=lambda f: f[0] + f[1] * m)
                be = min(beta_c, key=lambda f: f[0] + f[1] * m)
                rows += dv.integrate_between(psiL, [al], [be], p, q)
            Gl = (gate_mult * G0[i], gate_mult * G1[i])
            base = [(ZERO, ZERO), (HALF, ZERO), (2 * T[i], 2 * AA[i]), (2 * T[i] + HALF, 2 * AA[i]), Gl]
            pts = sorted({ZERO, QUARTER} | dv.crossings(base, ZERO, QUARTER))
            for p, q in zip(pts, pts[1:]):
                m = (p + q) / 2
                val = lambda f: f[0] + f[1] * m
                hh = (2 * T[i], 2 * AA[i]); hp = (2 * T[i] + HALF, 2 * AA[i])
                G = max([(ZERO, ZERO), Gl], key=val)
                Gfree = max([(ZERO, ZERO), (2 * G0[i], 2 * G1[i])], key=val)
                mn = min([hp, Gfree], key=val)
                ell = max([(ZERO, ZERO), (mn[0] - hh[0], mn[1] - hh[1])], key=val)
                e = max([hh, G], key=val)
                phi_ = max([e, min([(HALF, ZERO), hp], key=val)], key=val)
                integ = []
                if e != phi_:
                    integ = dv.integrate_between(psi, [(HALF + e[0] / 2, e[1] / 2)], [(HALF + phi_[0] / 2, phi_[1] / 2)], p, q)
                sub = sorted({p, q} | {a for a, _, _ in integ} | {bb for _, bb, _ in integ})
                for a, bb in zip(sub, sub[1:]):
                    md = (a + bb) / 2
                    poly = [ell[0] * cfree, ell[1] * cfree]
                    for a2, b2, p2 in integ:
                        if a2 <= md <= b2:
                            poly = dv.padd(poly, [factor * x for x in p2])
                    rows.append((HALF + a, HALF + bb, dv.pcomp(poly, -HALF, ONE)))
            newb[i] = sorted(rows)
        c = {i: dv.pp_integral(b[i]) for i in "AB"}
        b = newb
        for i in "AB":
            V[(i, d)] = dv.pp_integral(b[i])
    return V

def main():
    direct = {}
    for d in (3, 4):
        for i in "AB":
            pieces, _ = dv.unfold(i, d)
            direct[(i, d)] = sum((dv.chain_volume(cons, d) for _, cons, _ in pieces), ZERO)
    base = op_vol(4, None)
    print("unmutated operator equals direct at d = 3, 4:", all(base[k] == direct[k] for k in direct))
    muts = ["continuation factor 1 instead of 2", "free branch uses c_B", "lower rows integrate b_A",
            "gate not doubled in (6.5)", "lower clip 1/2+f_i raised by 1/100"]
    detected = 0
    for mname in muts:
        V = op_vol(4, mname)
        diffs = ["%s,%d: rel. diff %.2e" % (i, d, float((V[(i, d)] - direct[(i, d)]) / direct[(i, d)]))
                 for (i, d) in sorted(direct) if V[(i, d)] != direct[(i, d)]]
        detected += bool(diffs)
        print("mutation '%s': %s" % (mname, "; ".join(diffs) if diffs else "NOT DETECTED"))
    print("mutations detected by exact comparison at d <= 4: %d of %d" % (detected, len(muts)))
    # sample fibre values (direct = operator), to show they are not trivial
    opf = df.operator_fibres(5)
    samples_equal = True
    for d, i, x in ((4, "B", Fr(3, 10)), (4, "B", Fr(1, 2) + Fr(1, 7)), (5, "A", Fr(1, 2) + Fr(1, 20)), (5, "B", Fr(37, 100))):
        pieces, _ = dv.unfold(i, d)
        print("sample b_%s,%d(%s): direct %.12f operator %.12f equal %s" % (
            i, d, x, float(df.direct_fibre(pieces, d, x)), float(df.pp_eval(opf[d][i], x)),
            df.direct_fibre(pieces, d, x) == df.pp_eval(opf[d][i], x)))
        samples_equal &= (df.direct_fibre(pieces, d, x) == df.pp_eval(opf[d][i], x))
    # d = 5: the mutation 'free branch uses c_B' cannot show at d <= 4, because c_A = c_B there
    for i in "AB":
        pieces, _ = dv.unfold(i, 5)
        direct[(i, 5)] = sum((dv.chain_volume(cons, 5) for _, cons, _ in pieces), ZERO)
    base5 = op_vol(5, None)
    print("unmutated operator equals direct at d = 5:", all(base5[(i, 5)] == direct[(i, 5)] for i in "AB"))
    unmutated_equal = all(base[k] == direct[k] for k in base) and all(base5[k] == direct[k] for k in direct)
    detected5 = 0
    for mname in muts:
        V = op_vol(5, mname)
        diffs = ["%s,%d: rel. diff %.3e" % (i, d, float((V[(i, d)] - direct[(i, d)]) / direct[(i, d)]))
                 for (i, d) in sorted(direct) if d == 5 and V[(i, d)] != direct[(i, d)]]
        detected5 += any(V[k] != direct[k] for k in direct)
        print("mutation '%s' at d = 5: %s" % (mname, "; ".join(diffs) if diffs else "NOT DETECTED"))
    print("mutations detected by exact comparison at d <= 5: %d of %d" % (detected5, len(muts)))
    ok = detected5 == len(muts) and unmutated_equal and samples_equal
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
