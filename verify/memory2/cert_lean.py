#!/usr/bin/env python3
"""
cert_lean.py -- memory-lean driver for cert_exact.py (same Grid, same exact row routine rows_for, same
certificate logic); the state B is stored as int32 (values < 2^30), the unnormalised rows as int64 and
shifted in place, and the final ratio checks run context row by context row.
usage: cert_lean.py PROFILE M NT ITERS [upper=1]
"""
import sys, time, json, hashlib
import numpy as np
from fractions import Fraction as Fr
import cert_exact as ce

def prefix32(B32, Dp):
    NT, N = B32.shape
    pre = np.zeros((NT, N + 2), dtype=np.int64)
    np.cumsum(B32, axis=1, dtype=np.int64, out=pre[:, 1:N + 1])
    pre[:, N + 1] = pre[:, N]
    assert 4*Dp*int(pre[:, N].max()) < ce.I64MAX
    return pre

def apply(g, r, B32, rho, low):
    pre = prefix32(B32, g.Dp)
    Bn = np.empty(B32.shape, dtype=np.int64)
    for i in range(g.NT):
        Bn[i] = ce.rows_for(g, pre, rho, i, False, low)
    rn = ce.rows_for(g, pre, rho, None, True, low)
    del pre
    rhon = int(g.Dp)*int(r.sum())
    return rn, Bn, rhon

def extremes(g, r, B32, rho, rn, Bn, rhon):
    assert int(r.min()) > 0 and int(B32.min()) > 0 and rho > 0
    mn = min(float((rn/r).min()), rhon/rho); mx = max(float((rn/r).max()), rhon/rho)
    for i in range(g.NT):
        q = Bn[i]/B32[i]
        mn = min(mn, float(q.min())); mx = max(mx, float(q.max()))
    return mn/g.D, mx/g.D

def exact(g, r, B32, rho, rn, Bn, rhon, L, low):
    p, q = L.numerator, L.denominator
    bad = redo = 0
    def chk(num, den):
        nonlocal bad, redo
        rat = num/(den*float(g.D))                     # relative error < 1e-15
        near = np.nonzero(rat < float(L)*(1 + 1e-12))[0] if low else np.nonzero(rat > float(L)*(1 - 1e-12))[0]
        redo += near.size
        for k in near.tolist():
            a = int(num[k])*q; b = p*g.D*int(den[k])
            if (low and a < b) or ((not low) and a > b): bad += 1
    chk(rn, r)
    for i in range(g.NT): chk(Bn[i], B32[i])
    a = int(rhon)*q; b = p*g.D*int(rho)
    if (low and a < b) or ((not low) and a > b): bad += 1
    return bad, redo

def renorm(g, rn, Bn, rhon, up):
    m = max(int(rn.max()), int(Bn.max()), int(rhon))
    sh = max(0, m.bit_length() - g.bits + 1)
    np.right_shift(Bn, sh, out=Bn)
    rn = rn >> sh; rhon = int(rhon) >> sh
    if up:
        Bn += 1; rn = rn + 1; rhon += 1
    B32 = Bn.astype(np.int32)
    assert int(B32.max()) < 2**31 - 1
    return rn, B32, rhon

def digest(r, B32, rho):
    h = hashlib.sha256(); h.update(np.ascontiguousarray(r).tobytes())
    h.update(np.ascontiguousarray(B32.astype(np.int64)).tobytes()); h.update(str(int(rho)).encode())
    return h.hexdigest()

def main():
    name = sys.argv[1]; M = int(sys.argv[2]); NT = int(sys.argv[3]); iters = int(sys.argv[4])
    do_up = len(sys.argv) < 6 or sys.argv[5] == '1'
    g = ce.Grid(ce.PROFILES[name], M, NT); t0 = time.time()
    t = 2**(g.bits - 1)
    r = np.zeros(g.N, dtype=np.int64); r[:2*M] = t
    B32 = np.zeros((NT, g.N), dtype=np.int32); B32[:, :2*M] = t
    rho = t
    res = dict(profile=name, M=M, NT=NT, x_mesh=f"1/{g.Np}", context_mesh=f"{g.K}/{g.Np}", iters=iters, D=g.D, state_bits=g.bits)
    for k in range(iters):
        rn, Bn, rhon = apply(g, r, B32, rho, True)
        if (k + 1) % 10 == 0 and int(B32.min()) > 0 and int(r.min()) > 0:
            mn, mx = extremes(g, r, B32, rho, rn, Bn, rhon)
            print(f"  low it {k+1:3d}: A_lo w / w in [{mn:.12f}, {mx:.12f}]  t={time.time()-t0:.0f}s", flush=True)
        r, B32, rho = renorm(g, rn, Bn, rhon, False); del Bn
    rn, Bn, rhon = apply(g, r, B32, rho, True)
    mn, mx = extremes(g, r, B32, rho, rn, Bn, rhon)
    L = Fr(int(mn*1e9) - 1, 10**9)
    bad, redo = exact(g, r, B32, rho, rn, Bn, rhon, L, True)
    res.update(lower_float=mn, lower_certified=str(L), lower_certified_decimal=float(L), lower_exact_failures=bad,
               lower_cells_redone_exactly=redo, lower_vector_sha256=digest(r, B32, rho),
               lower_vector_min=int(min(r.min(), B32.min(), rho)))
    print(json.dumps(res), flush=True)
    del rn, Bn
    if do_up:
        r = r + 1; B32 += 1; rho += 1
        for k in range(iters):
            rn, Bn, rhon = apply(g, r, B32, rho, False)
            if (k + 1) % 10 == 0:
                mn_u, mx_u = extremes(g, r, B32, rho, rn, Bn, rhon)
                print(f"  up  it {k+1:3d}: A_up u / u in [{mn_u:.12f}, {mx_u:.12f}]  t={time.time()-t0:.0f}s", flush=True)
            r, B32, rho = renorm(g, rn, Bn, rhon, True); del Bn
        rn, Bn, rhon = apply(g, r, B32, rho, False)
        mn_u, mx_u = extremes(g, r, B32, rho, rn, Bn, rhon)
        U = Fr(int(mx_u*1e9) + 2, 10**9)
        bad_u, redo_u = exact(g, r, B32, rho, rn, Bn, rhon, U, False)
        res.update(upper_float=mx_u, upper_certified=str(U), upper_certified_decimal=float(U), upper_exact_failures=bad_u,
                   upper_cells_redone_exactly=redo_u, upper_vector_sha256=digest(r, B32, rho))
    res['seconds'] = round(time.time() - t0, 1)
    print(json.dumps(res), flush=True)

if __name__ == '__main__':
    main()
