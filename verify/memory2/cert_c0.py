"""cert_c0.py -- the explicit constant c_0 in |R_d| >= c_0 L^d, from the certificate's own iteration.

Runs the sceptic's lower iteration UNCHANGED (cert_lean.apply / renorm, 40 steps from the exact seed
w_0 = 2^30 * Phi_2) and records the shifts s_k, so that the exact scale
     sigma_k = 2^30 * D^k / 2^(s_0 + ... + s_{k-1})       with   w_k <= sigma_k * Phi_{2+k}
is known (Phi_d = (r_d, B_d, |R_{d-1}|), the true state; this inequality is what Lemma V of
VOLUME-CHECK.md plus A_lo <= T give).  Checks that the final vector has the certificate's hash, and
prints the certified lower bounds |R_{1+k}| >= rho(w_k)/sigma_k for every k, and
     c_0 = (rho(w_40)/sigma_40) * L^(-41),   so that  |R_d| >= c_0 L^d  for all d >= 41,
L = 559610553/10^9 (the certificate: T w_40 >= L w_40, replayed separately).
usage: cert_c0.py M NT ITERS
"""
import sys
import time
from fractions import Fraction as Fr

import numpy as np

import cert_exact as ce
import cert_lean as cl


def main():
    M, NT, iters = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    g = ce.Grid(ce.PROFILES["m2"], M, NT)
    t = 2 ** (g.bits - 1)
    r = np.zeros(g.N, dtype=np.int64); r[:2 * M] = t
    B32 = np.zeros((NT, g.N), dtype=np.int32); B32[:, :2 * M] = t
    rho = t
    S = 0
    t0 = time.time()
    for k in range(iters):
        sigma = Fr(2 ** g.bits * g.D ** k, 2 ** S)
        lowR = Fr(int(rho)) / sigma
        print("k=%2d  certified |R_%d| >= %.12e   (sum of shifts %d)" % (k, 1 + k, float(lowR), S), flush=True)
        rn, Bn, rhon = cl.apply(g, r, B32, rho, True)
        m = max(int(rn.max()), int(Bn.max()), int(rhon))
        sh = max(0, m.bit_length() - g.bits + 1)
        r, B32, rho = cl.renorm(g, rn, Bn, rhon, False)
        del Bn
        S += sh
    sigma = Fr(2 ** g.bits * g.D ** iters, 2 ** S)
    h = cl.digest(r, B32, rho)
    L = Fr(559610553, 10 ** 9)
    lowR = Fr(int(rho)) / sigma
    c0 = lowR / L ** (iters + 1)
    print("final vector sha256 %s  (certificate: 799d84b1c052d556a4456b838020af3e57171a37f417f60126551224498f4db5)" % h)
    print("rho(w_%d) = %d, min entry %d, sum of shifts %d" % (iters, int(rho), int(min(r.min(), B32.min(), rho)), S))
    print("certified |R_%d| >= %.15e" % (iters + 1, float(lowR)))
    print("c_0 = |R_%d|_lower / L^%d = %.12f   =>   |R_d| >= %.9f * (559610553/10^9)^d for all d >= %d"
          % (iters + 1, iters + 1, float(c0), float(c0) * (1 - 1e-9), iters + 1))
    print("(%.0fs)" % (time.time() - t0))


if __name__ == "__main__":
    main()
