#!/usr/bin/env python3
"""Referee's check of the constants and of the transfer optimisation.
(1) 60-digit decimal values (decimal's ln and sqrt are correctly rounded).
(2) A rigorous rational test of the stated twelve-decimal intervals for C_0 and C_1:
    C = 2 sqrt(2 ln(1/lam)) lies in (L, U)  iff  exp(L^2/8) < 1/lam < exp(U^2/8),
    with exp evaluated by its Taylor series and an explicit remainder bound.
(3) The transfer optimisation: omega(m) = L m + 2 ln N/(d m) is minimised at m* = sqrt(2 ln N/(d L)),
    with minimum 2 sqrt(2 L ln N / d); with V = lam^d this is 2 sqrt(2 ln(1/lam)) sqrt(ln N).
Usage: python3 -I -B check_constants.py"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Fr
import math
import sys
getcontext().prec = 60

def C_of_rate(lam):            # lam a Fraction
    return 2 * (2 * (D(lam.denominator) / D(lam.numerator)).ln()).sqrt()

def exp_bounds(q, n=60):
    """Rational lower and upper bounds for exp(q), 0 <= q < 1."""
    s, term = Fr(0), Fr(1)
    for k in range(n + 1):
        s += term
        term = term * q / (k + 1)
    # remainder sum_{k>n} q^k/k! <= term * (1/(1-q)) where term = q^{n+1}/(n+1)!
    return s, s + term / (1 - q)

def check_interval(name, lam, Ls, Us):
    L, U = Fr(Ls), Fr(Us)
    inv = 1 / lam
    lo_L, hi_L = exp_bounds(L * L / 8)
    lo_U, hi_U = exp_bounds(U * U / 8)
    ok_low = hi_L < inv        # exp(L^2/8) < 1/lam  => C > L
    ok_up = lo_U > inv         # exp(U^2/8) > 1/lam  => C < U
    print("%s: rigorous test  %s < C < %s : lower %s, upper %s" % (name, Ls, Us, ok_low, ok_up))
    return ok_low and ok_up

lam0 = Fr(1119, 2000)
lam1 = Fr(2797562789, 5000000000)
lam2 = Fr(5595134843, 10 ** 10)
lam0s = Fr(459057877794459901227749, 820459007064394740000000)
lam1p = Fr(2797575403, 5000000000)
print("C_0 = 2 sqrt(2 ln(2000/1119)) =", C_of_rate(lam0))
print("C_1 =", C_of_rate(lam1))
print("C_2 (rate 5595134843/10^10) =", C_of_rate(lam2))
print("constant at lambda_0^* =", C_of_rate(lam0s))
print("2 sqrt(2 ln(1/lambda_1^+)) =", C_of_rate(lam1p))
print("Behrend 2 sqrt(2 ln 2) =", 2 * (2 * D(2).ln()).sqrt())
print("EHPS 2 sqrt(ln(24/7)) =", 2 * ((D(24) / D(7)).ln()).sqrt())
print("   as a rate: sqrt(7/24) =", (D(7) / D(24)).sqrt(), " and 2 sqrt(2 ln(1/sqrt(7/24))) =", 2 * (2 * (D(1) / (D(7) / D(24)).sqrt()).ln()).sqrt())
print("Hunter 2 sqrt(ln(32/9)) =", 2 * ((D(32) / D(9)).ln()).sqrt())
print("claim 2.17551: 2 sqrt((2/3) ln(100663296/17063783)) =", 2 * ((D(2) / D(3)) * (D(100663296) / D(17063783)).ln()).sqrt())
print("   its rate per coordinate (17063783/100663296)^(1/3) =", (D(17063783) / D(100663296)) ** (D(1) / D(3)),
      "; < lambda_0^3 exactly:", Fr(17063783, 100663296) < lam0 ** 3)
ok = check_interval("C_0", lam0, "2.155387206476", "2.155387206477")
ok &= check_interval("C_1", lam1, "2.155345553361", "2.155345553362")
ok &= (Fr(17063783, 100663296) < lam0 ** 3)
print("lambda_1 = 0.5595125578 exactly:", lam1 == Fr(5595125578, 10 ** 10), "; lambda_1 > lambda_0:", lam1 > lam0)
ok &= (lam1 == Fr(5595125578, 10 ** 10) and lam1 > lam0)
print("lambda_1 < lambda_2 <= lambda_0^* < 5595134844/10^10:", lam1 < lam2 <= lam0s < Fr(5595134844, 10 ** 10))
ok &= (lam1 < lam2 <= lam0s < Fr(5595134844, 10 ** 10))

# (3) transfer optimisation, numerically for illustration (not a proof)
for (d, V, label) in ((1, 0.5, "Behrend block (0,1/2), d=1"), (2, 7 / 24, "EHPS planar block, area 7/24"), (10, 0.5595 ** 10, "a block with V = 0.5595^d, d=10")):
    L = math.log(1 / V)
    for lnN in (1e6, 1e12):
        ms = math.sqrt(2 * lnN / (d * L))
        best = min(L * m + 2 * lnN / (d * m) for m in range(max(1, int(ms) - 3), int(ms) + 4))
        print("%-34s ln N = %.0e: min_m omega(m)/sqrt(ln N) = %.9f ; 2 sqrt(2 L/d) = %.9f" % (label, lnN, best / math.sqrt(lnN), 2 * math.sqrt(2 * L / d)))
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
