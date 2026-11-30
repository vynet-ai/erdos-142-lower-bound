"""check_numbers_m2.py -- exact recomputation of every number that SECTION-MEMORY2.md states outside the
certificate itself: the properties (Q1)-(Q5) of the profile, the depth-three volume, the grid constants of the
certificate, the constant c_0 from the three integers the certificate run reports, the constants C and all
comparisons.  Rational arithmetic (fractions) for every inequality; 80-digit decimal arithmetic for logarithms
and square roots.  Standard library only; writes nothing.  Every check is an assert: never run with -O.

usage: python3 -I -B check_numbers_m2.py
"""
import sys
from fractions import Fraction as Fr
from decimal import Decimal, getcontext
from math import lcm

if not __debug__:
    sys.exit("refusing to run with -O: the checks are assert statements")

getcontext().prec = 80
H, Q, TQ = Fr(1, 2), Fr(1, 4), Fr(3, 4)

# ---- the profile (Section 10.1) -------------------------------------------------------------------
def cut(t, x):        # cut-off 1/2 + f(t,x) of the inner blocks
    return Fr(11, 40) + Fr(1417, 1000) * x - Fr(27, 1000) * t
def f(t, x):
    return cut(t, x) - H
def h(t, u):
    return 2 * f(t, u)
def gpiece(t, x):
    return Fr(8, 125) - Fr(11, 30) * x - Fr(4, 25) * t
def g(t, x):
    return max(Fr(0), gpiece(t, x))
def cut0(x):          # cut-off 1/2 + f_0(x) of the root
    return Fr(31, 100) + Fr(121, 100) * x
def h0(u):
    return 2 * (cut0(u) - H)

assert f(0, 0) == Fr(-9, 40) and h(0, 0) == Fr(-9, 20) and cut0(0) - H == Fr(-19, 100) and h0(0) == Fr(-19, 50)
box = [(t, x) for t in (Fr(0), H) for x in (Fr(0), H)]          # closed lower rows [0,1/2]^2
ubox = [(t, u) for t in (Fr(0), H) for u in (Fr(0), Q)]         # closed upper rows [0,1/2]x[0,1/4]
# affine functions take their extremes at corners; g = max(0, affine) is convex, so its max is at a corner
cmin, cmax = min(cut(*p) for p in box), max(cut(*p) for p in box)
gmax = max(g(*p) for p in box)
cupmax = max(cut(*p) for p in ubox)
hmin, hmax = min(h(*p) for p in ubox), max(h(*p) for p in ubox)
assert cmin == Fr(523, 2000) and cmax == Fr(1967, 2000)
assert gmax == Fr(8, 125) and 2 * gmax == Fr(16, 125) < H
assert gmax < cmin                                                # (Q5): g < 1/2 + f on the closed box
assert cupmax == Fr(2517, 4000) < TQ                              # (Q4)
assert (hmin, hmax) == (Fr(-477, 1000), Fr(517, 2000)) and hmax < H and hmin > -H   # (Q3)
assert cut0(Q) == Fr(49, 80) < TQ and cut0(0) == Fr(31, 100) and cut0(H) == Fr(183, 200)
assert (h0(0), h0(Q)) == (Fr(-19, 50), Fr(9, 40))
assert cut0(Fr(4, 11)) == TQ                                       # root cut-off reaches 3/4 at x = 4/11
assert gpiece(0, Fr(48, 275)) == 0 and gpiece(Fr(2, 5), 0) == 0    # zero line of the gate piece
assert Fr(11, 30) ** 2 + Fr(4, 25) ** 2 < Fr(41, 100) ** 2           # (Q2): Lipschitz constant of g < 41/100
# where the inner cut-off reaches 3/4 on the lower band: x = (475 + 27 t)/1417, inside (0, 1/2) for all t
for t in (Fr(0), H):
    x = (Fr(475) + 27 * t) / 1417
    assert cut(t, x) == TQ and 0 < x < H
print("profile: min cut-off", cmin, " max cut-off on lower rows", cmax, " max gate", gmax,
      " max cut-off on upper rows", cupmax, " h in [%s, %s]" % (hmin, hmax), " root:", cut0(Q), h0(0), h0(Q))

# ---- depth three (Section 10.7) -------------------------------------------------------------------
# V_3 = int_0^{1/2} (1/2) min(1/2, cut0(x)) dx + int_0^{1/4} (1/2) max(0, -h0(u)) du
x1 = Fr(19, 121)
assert cut0(x1) == H and h0(x1) == 0
low = Fr(31, 100) * x1 + Fr(121, 200) * x1 ** 2 + H * (H - x1)
up = Fr(19, 50) * x1 - Fr(121, 100) * x1 ** 2
V3 = low / 2 + up / 2
assert low / 2 == Fr(5689, 48400) and up / 2 == Fr(361, 24200) and V3 == Fr(6411, 48400)
print("V_3 =", V3, "= lower part", low / 2, "+ upper part", up / 2)

# ---- the grid of the certificate (Section 10.8) ---------------------------------------------------
dens = [Fr(11, 40), Fr(1417, 1000), Fr(-27, 1000), Fr(8, 125), Fr(-11, 30), Fr(-4, 25), Fr(31, 100), Fr(121, 100)]
Dp = lcm(4, *[v.denominator for v in dens])
Mg, NT = 24000, 2400
Np, N, K = 4 * Mg, 3 * Mg, (2 * Mg) // NT
Dc = Dp * Np
bits = min(30, 62 - 2 - (Dp * N).bit_length())
assert (Dp, Np, N, K, Dc, bits) == (3000, 96000, 72000, 20, 288000000, 30)
assert NT * N + N == 172872000
print("grid: Dp =", Dp, " x-cells per unit", Np, " x-cells", N, " x-cells per context cell", K,
      " denominator", Dc, " state bits", bits, " cells", NT * N + N)

# ---- c_0 from the integers reported by the replay of cert_c0.py ------------------------------------
lam = Fr(559610553, 10 ** 9)
lam_up = Fr(111932197, 2 * 10 ** 8)
rho40, S = 339377366, 1091
kappa40 = Fr(2 ** S, 2 ** 30 * Dc ** 40)          # Phi_42 >= kappa40 * w_40
V41_low = kappa40 * rho40
c0 = V41_low / lam ** 41
assert Fr(353, 10 ** 13) < V41_low < Fr(354, 10 ** 13)
assert Fr(766455666, 10 ** 9) < c0 < Fr(766455667, 10 ** 9)
print("certified |R_41| >= %s...   c_0 = %s... (rounded down)" % (str(Decimal(V41_low.numerator) / Decimal(V41_low.denominator))[:16],
                                                              str(Decimal(c0.numerator) / Decimal(c0.denominator))[:14]))

# ---- constants (Section 10.0) ---------------------------------------------------------------------
def D(fr):
    return Decimal(fr.numerator) / Decimal(fr.denominator)
def C_of(l):
    return 2 * (2 * (1 / D(l)).ln()).sqrt()
def down12(x):
    return str(x.quantize(Decimal(10) ** -12, rounding="ROUND_FLOOR"))
def up12(x):
    return str(x.quantize(Decimal(10) ** -12, rounding="ROUND_CEILING"))

lam0 = Fr(1119, 2000)
lam1 = Fr(2797562789, 5000000000)
lam1p = Fr(2797575403, 5000000000)
lam2 = Fr(5595134843, 10 ** 10)
lam0s = Fr(459057877794459901227749, 820459007064394740000000)
Vpub = Fr(17063783, 100663296)                   # best public block located, three dimensions
Cm, C0, C1, C2, C1p, Cmp = C_of(lam), C_of(lam0), C_of(lam1), C_of(lam2), C_of(lam1p), C_of(lam_up)
Cpub = 2 * (Decimal(2) / 3 * (1 / D(Vpub)).ln()).sqrt()
assert lam > lam1p > lam0s > lam2 > lam1 > lam0                       # exact
assert 559610553 * 2000 > 1119 * 10 ** 9 and 559610553 * 5000000000 > 2797575403 * 10 ** 9
assert lam ** 3 > Vpub and 17063783 * 10 ** 27 < 559610553 ** 3 * 100663296
assert lam_up > lam
Bplan = Fr(6082231, 20000000)                    # effective planar base of the coupled-fibre claim [P8]
assert Bplan < lam ** 2
Cplan = 2 * ((1 / D(Bplan)).ln()).sqrt()
for name, val in (("C_m", Cm), ("C_m^+ (limit point bound)", Cmp), ("C_0", C0), ("C_1", C1), ("C_2", C2),
                  ("2 sqrt(2 ln(1/lambda_1^+))", C1p), ("public best located", Cpub),
                  ("coupled-fibre claim [P8]", Cplan)):
    print("%-30s %s < . < %s" % (name, down12(val), up12(val)))
assert down12(Cm) == "2.155020516386" and up12(Cm) == "2.155020516387"
assert down12(C0) == "2.155387206476"
# Remark 10.24: the planar reducible sets of Remark 0.2(d) beat lambda_m * q for these q
for q, size in ((9, 30), (11, 42), (13, 57), (15, 72), (17, 92), (23, 171)):
    assert (q * lam) ** 2 < size
print("9 lambda_m =", D(9 * lam), "  23 lambda_m =", D(23 * lam), "  lambda_m^+ - lambda_m =", D(lam_up - lam))
# Proposition 10.21: the floating-point screen (three roundings of relative size 2^-53; margin 10^-12)
u53 = Fr(1, 2 ** 53)
assert (1 + u53) ** 2 / (1 - u53) - 1 < Fr(5, 10 ** 16)              # quotient a / (b * D_c)
assert (1 + u53) ** 3 - 1 < Fr(4, 10 ** 16)                          # threshold lambda * (1 + 10^-12)
assert (1 + Fr(1, 10 ** 12)) * (1 - Fr(4, 10 ** 16)) / (1 + Fr(5, 10 ** 16)) > (1 + Fr(1, 10 ** 12)) * (1 - Fr(1, 10 ** 15)) > 1
print("lambda_m - lambda_0      =", D(lam - lam0))
print("C_0 - C_m                =", str(C0 - Cm)[:16])
print("C_1 - C_m                =", str(C1 - Cm)[:16])
print("C_2 - C_m                =", str(C2 - Cm)[:16])
print("2sqrt(2ln(1/l1+)) - C_m  =", str(C1p - Cm)[:16])
print("public best - C_m        =", str(Cpub - Cm)[:16])
print("ALL CHECKS PASSED")
