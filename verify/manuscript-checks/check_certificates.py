"""Independent exact re-check of the two certificates of MANUSCRIPT.md (Propositions 7.3 and 7.4).

Standard library only.  Reads the two witness files given on the command line (read-only), checks
their SHA-256 against the values recorded in Appendix A of the manuscript, and writes nothing.

This program was written separately from the stored verifiers: the operator rows are coded from
formulas (6.2)-(6.5) of the manuscript, and the partition is rebuilt from the breakpoints of
Table 7.1 (active breakpoints only), the output knots and the preimages of the input knots under
the two moving limits.  On every piece it also tests, by an exact identity at the quarter point,
that T v is one quadratic polynomial and v one affine function there.

What a PASS means: finitely many exact rational inequalities hold.  Nothing more.

Usage:
  python3 -I -B check_certificates.py <tower-absorbing-spline.json> <absorbing-profile-bracket-vector.json>
"""
from bisect import bisect_right
from fractions import Fraction as Q
from math import floor, ceil
import hashlib
import json
import sys

O, H, U = Q(0), Q(1, 2), Q(3, 4)
PAR = {
    'A': dict(t=Q(-187, 1000), a=Q(299, 250), beta=Q(0), gamma=Q(0)),
    'B': dict(t=Q(-2323, 10000), a=Q(178, 125), beta=Q(1, 42), gamma=Q(9, 50)),
}
# breakpoints of Table 7.1 (lower band in x, upper band in u = x - 1/2), with the band ends
BREAK_LOWER = {'A': [O, Q(19, 52), H], 'B': [O, Q(25, 189), Q(4823, 14240), H]}
BREAK_UPPER = {'A': [O, Q(187, 1196), Q(1, 4)],
               'B': [O, Q(1283, 336840), Q(25, 189), Q(2323, 14240), Q(1, 4)]}


def f(i, x):
    return PAR[i]['t'] + PAR[i]['a'] * x


def g(i, x):
    return max(O, PAR[i]['beta'] - PAR[i]['gamma'] * x)


def h(i, u):
    return 2 * f(i, u)


class PL:
    """Piecewise linear function on [0,3/4] with its exact primitive; one jump allowed per knot."""

    def __init__(self, lower_knots, upper_knots, lower_vals, upper_vals):
        assert lower_knots[0] == O and lower_knots[-1] == H == upper_knots[0] and upper_knots[-1] == U
        assert len(lower_vals) == len(lower_knots) and len(upper_vals) == len(upper_knots)
        self.nl = len(lower_knots) - 1
        self.k = list(lower_knots) + list(upper_knots[1:])
        self.left = list(lower_vals[:-1]) + list(upper_vals[:-1])
        self.right = list(lower_vals[1:]) + list(upper_vals[1:])
        assert all(a < b for a, b in zip(self.k, self.k[1:]))
        self.cum = [O]
        for j in range(len(self.left)):
            self.cum.append(self.cum[-1] + (self.k[j + 1] - self.k[j]) * (self.left[j] + self.right[j]) / 2)

    def prim(self, y):
        assert O <= y <= U
        j = min(bisect_right(self.k, y) - 1, len(self.left) - 1)
        a, b = self.k[j], self.k[j + 1]
        d = y - a
        return self.cum[j] + d * self.left[j] + (self.right[j] - self.left[j]) * d * d / (2 * (b - a))

    def val(self, x, band):
        j = bisect_right(self.k, x) - 1
        j = min(j, self.nl - 1) if band == 0 else max(self.nl, min(j, len(self.left) - 1))
        a, b = self.k[j], self.k[j + 1]
        assert a <= x <= b
        return self.left[j] + (self.right[j] - self.left[j]) * (x - a) / (b - a)


def limits_lower(i, x):
    """(lower limit, upper limit, free length) of the lower row (6.3)."""
    return g(i, x), min(U, H + f(i, x)), O


def limits_upper(i, u):
    """(lower limit, upper limit, free length) of the upper row (6.4)-(6.5); limits in the variable v = 1/2 + s/2."""
    hh, G = h(i, u), 2 * g(i, u)
    free = max(O, min(hh + H, G) - hh)
    e, ff = max(hh, G), min(H, hh + H)
    if ff <= e:  # empty continuation interval: both limits equal, the integral is zero
        return H + e / 2, H + e / 2, free
    return H + e / 2, H + ff / 2, free


def row(i, band, w, PB, cA):
    lo, hi, free = (limits_lower if band == 0 else limits_upper)(i, w)
    assert O <= lo <= hi <= U
    return PB.prim(hi) - PB.prim(lo) if band == 0 else free * cA + 2 * (PB.prim(hi) - PB.prim(lo))


def partition(i, band, out_knots, in_knots):
    """Breakpoints, output knots, and preimages of the input knots under the two active limits."""
    brk = BREAK_LOWER[i] if band == 0 else BREAK_UPPER[i]
    lim = limits_lower if band == 0 else limits_upper
    pts = set(brk) | set(out_knots)
    for a, b in zip(brk, brk[1:]):
        fa, fb, fm, fq = lim(i, a), lim(i, b), lim(i, (a + b) / 2), lim(i, a + (b - a) / 3)
        for c in range(3):  # two limits and the free length are affine on each region
            assert fm[c] == (fa[c] + fb[c]) / 2 and fq[c] == fa[c] + (fb[c] - fa[c]) / 3, (i, band, a, b, c)
        if fa[0] == fa[1] and fb[0] == fb[1]:
            continue  # the integral vanishes identically on this region: no moving limit to follow
        for c in range(2):
            ya, yb = fa[c], fb[c]
            if ya == yb:
                continue
            lo, hi = min(ya, yb), max(ya, yb)
            for kn in in_knots:
                if lo < kn < hi:
                    pts.add(a + (kn - ya) * (b - a) / (yb - ya))
    lo, hi = brk[0], brk[-1]
    return sorted(p for p in pts if lo <= p <= hi)


def check(types, out_knots_lower, out_knots_upper, rates):
    """types: {'A':(PL,scalar),'B':(PL,scalar)}.  Returns exact min and max Bernstein comparison numbers."""
    PB, cA = types['B'][0], types['A'][1]
    in_knots = PB.k
    lo = hi = None
    pieces = {}
    stats = dict(not_quadratic=0, negative_middle={str(r): 0 for r in rates})
    ok = {str(r): True for r in rates}
    for i in 'AB':
        own, c = types[i]
        ratio = own.cum[-1] / c  # scalar row: integral of v_i over (0,3/4) against c_i
        lo = ratio if lo is None else min(lo, ratio)
        hi = ratio if hi is None else max(hi, ratio)
        for r in rates:
            if own.cum[-1] < r * c:
                ok[str(r)] = False
        for band in (0, 1):
            if band == 0:
                pts = partition(i, 0, out_knots_lower, in_knots)
                phys = lambda w: w
            else:
                # limits_upper returns its limits in the variable v = 1/2 + s/2, so the input knots are used as they are
                pts = partition(i, 1, [x - H for x in out_knots_upper], in_knots)
                phys = lambda w: w + H
            pieces[(i, band)] = len(pts) - 1
            def tv(w):
                return row(i, band, w, PB, cA)
            def vv(w):
                return own.val(phys(w), band)
            a = pts[0]
            Ta, va = tv(a), vv(a)
            for b in pts[1:]:
                Tb, vb = tv(b), vv(b)
                m = (a + b) / 2
                Tm, vm = tv(m), vv(m)
                q = a + (b - a) / 4
                Tq, vq = tv(q), vv(q)
                # T v is one quadratic and v one affine function on [a,b]: exact quarter-point identities
                if Tq != (3 * Ta + 6 * Tm - Tb) / 8 or vm != (va + vb) / 2 or vq != (3 * va + vb) / 4:
                    stats['not_quadratic'] += 1
                mid = 2 * Tm - (Ta + Tb) / 2  # middle Bernstein coefficient of T v
                for wgt in (Ta / va, Tb / vb, 2 * mid / (va + vb)):
                    lo = min(lo, wgt)
                    hi = max(hi, wgt)
                for r in rates:
                    y0, y1, bm = Ta - r * va, Tb - r * vb, mid - r * (va + vb) / 2
                    if bm < 0:
                        stats['negative_middle'][str(r)] += 1
                    if not (y0 >= 0 and y1 >= 0 and (bm >= 0 or bm * bm <= y0 * y1)):
                        ok[str(r)] = False
                a, Ta, va = b, Tb, vb
    return lo, hi, pieces, stats, ok


def sha(path):
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()


SHA_WITNESS_0 = 'bfbee8f23e0bc1da472b130df9db330c8e75ea2e71b03cb532ee18e5220f7ac6'
SHA_WITNESS_1 = 'e049b9261d4fae7d7a625b631e4def0c5a5d583036b010fb034330ab62bb4879'


def main(p0, p1):
    out = {}
    assert sha(p0) == SHA_WITNESS_0 and sha(p1) == SHA_WITNESS_1, 'witness files differ from the recorded hashes'
    # ---- certificate for lambda_0 = 1119/2000 (uniform mesh 4800) ----
    obj = json.loads(open(p0).read())
    n = obj['mesh']
    assert n == 4800 and Q(obj['lower_rate']) == Q(1119, 2000)
    kl = [Q(j, n) for j in range(n // 2 + 1)]
    ku = [Q(j, n) for j in range(n // 2, 3 * n // 4 + 1)]
    types = {}
    for name, rec in zip('AB', obj['types']):
        par = list(map(Q, rec['parameters']))
        assert par == [PAR[name]['t'], PAR[name]['a'], PAR[name]['beta'], -PAR[name]['gamma']]
        lv, uv, c = list(map(Q, rec['lower'])), list(map(Q, rec['upper'])), Q(rec['scalar'])
        assert min(lv + uv + [c]) > 0 and max(lv + uv + [c]) <= 10 ** 14
        types[name] = (PL(kl, ku, lv, uv), c)
    lam0 = Q(1119, 2000)
    lo, hi, pieces, stats, ok = check(types, kl, ku, [lam0])
    assert stats['not_quadratic'] == 0 and ok[str(lam0)] and lo >= lam0
    out['certificate_lambda0'] = dict(
        witness_sha256=sha(p0), mesh=n, rate=str(lam0),
        all_values_positive_and_at_most_1e14=True,
        scalar_ratios={i: str(types[i][0].cum[-1] / types[i][1]) for i in 'AB'},
        pieces={k[0] + ('-lower' if k[1] == 0 else '-upper'): v for k, v in pieces.items()},
        pieces_total=sum(pieces.values()),
        negative_middle_coefficients=stats['negative_middle'][str(lam0)],
        pieces_where_Tv_is_not_one_quadratic=stats['not_quadratic'],
        exact_min_comparison_number=str(lo), exact_max_comparison_number=str(hi),
        verdict='PASS: T v >= (1119/2000) v on both closed bands of both types and in both scalar rows')
    # ---- two-sided certificate (mesh 2400 plus the ten additional knots of (7.6)) ----
    obj = json.loads(open(p1).read())
    n = obj['mesh']
    assert n == 2400
    extra_l = [Q(187, 1196), Q(19, 52), Q(25, 189), Q(2323, 14240), Q(4823, 14240)]
    extra_u = [H + z for z in (Q(187, 1196), Q(25, 189), Q(2323, 14240), Q(1283, 336840), Q(53783, 336840))]
    kl = sorted(set([Q(j, n) for j in range(n // 2 + 1)] + extra_l))
    ku = sorted(set([Q(j, n) for j in range(n // 2, 3 * n // 4 + 1)] + extra_u))
    assert len(kl) == 1206 and len(ku) == 606
    types = {}
    for name, vals, c in zip('AB', obj['values'], obj['scalars']):
        assert len(vals) == len(kl) + len(ku) and min(vals + [c]) > 0 and max(vals + [c]) <= 10 ** 14
        types[name] = (PL(kl, ku, list(map(Q, vals[:len(kl)])), list(map(Q, vals[len(kl):]))), Q(c))
    lam1, lam1u = Q(2797562789, 5000000000), Q(2797575403, 5000000000)
    lo, hi, pieces, stats, ok = check(types, kl, ku, [lam1])
    assert stats['not_quadratic'] == 0 and ok[str(lam1)] and lo >= lam1 and hi <= lam1u
    den = 10 ** 10
    out['certificate_lambda1'] = dict(
        witness_sha256=sha(p1), mesh=n, knots=[len(kl), len(ku)],
        all_values_positive_and_at_most_1e14=True,
        min_value=str(min(min(v) for v in obj['values'])),
        pieces={k[0] + ('-lower' if k[1] == 0 else '-upper'): v for k, v in pieces.items()},
        pieces_total=sum(pieces.values()),
        pieces_where_Tv_is_not_one_quadratic=stats['not_quadratic'],
        negative_middle_coefficients_at_lambda1=stats['negative_middle'][str(lam1)],
        exact_min_comparison_number=str(lo), exact_max_comparison_number=str(hi),
        floor_min_to_1e10=str(Q(floor(lo * den), den)), ceil_max_to_1e10=str(Q(ceil(hi * den), den)),
        verdict='PASS: (2797562789/5000000000) v <= T v <= (2797575403/5000000000) v on both closed bands of both types and in both scalar rows')
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
