#!/usr/bin/env python3
"""
cert_exact.py -- second sceptic's own two-sided step enclosure of the growth rate of a memory-2
context tower (context = the previous lower coordinate), written from the set definitions (rules
(L), (U), (G) of the proposal's section 3.1).  It shares no code with stepcert.py (the first
sceptic's enclosure) or with the proposal's code.

Volume recursion (Fubini; doubling preserves Haar measure).  State after depth d:
   r(x)        fibre volume of R_d over its leading coordinate x in (0,3/4)
   B(th, x)    fibre volume of S_d[th] over x, for contexts th in (0,1/2)
   rho         |R_(d-1)|
   B'(th, x)       = int_{g(th,x)}^{c(th,x)} B(x, w) dw                                  0 < x < 1/2
   B'(th, 1/2+u)   = phi * rho  +  2 int_{max(c, 1/2+g)}^{min(c+1/4, 3/4)} B(u, w) dw      0 < u < 1/4
        where c = c(th,u), g = g(th,u), phi = clamp(2g - 2c + 1, 0, 1/2) is the length of the free
        part (h, min(h+1/2, 2g)) of the lift window (h, h+1/2), h = 2c-1, and the continuation part
        (max(h,2g), min(1/2, h+1/2)) of the window is mapped to w = 1/2 + s/2 (Jacobian 2).
   r'(x), r'(1/2+u): the same with the root clip c0 and root gate g0 (child context = x, resp. u);
   rho' = int_0^{3/4} r.
Seed (depth 2): r = B = 1/2 on (0,1/2), 0 on (1/2,3/4); rho = |R_1| = 1/2.

Discretisation: N' = 4M x-cells per unit length (2M lower, M upper); NT context cells of K = 2M/NT
x-cells each (aligned with the x-grid, so the context x of a lower row of x-cell j lies in context
cell j // K, and the context u of an upper row of u-cell ju in context cell ju // K).
A state v is a nonnegative step function, constant on (context cell) x (x-cell).
LOWER operator A_lo: on each cell the integration limits are replaced by the narrowest interval
over the closed cell (inf of the clip, sup of the gate for the lower rows; for the upper rows the free
length phi(inf g, sup c) and the continuation interval (max(sup c, 1/2 + sup g), min(inf c + 1/4, 3/4))),
and the step function v is integrated EXACTLY between these limits (partial cells included; all limits
are rationals with denominator D = Dp*N', Dp = lcm of the profile denominators), so (A_lo v)_cell <=
(T v)(th, x) for every point of the cell, for every nonnegative step v.  UPPER operator A_up: widest
interval.  All row values are exact integers  D*(A v)  (int64, bounds asserted).

Certificate logic (both directions):
  lower: w_0 = exact seed (a positive multiple of the true depth-2 state); w_(k+1) = floor(A_lo w_k / 2^s_k)
         (exact integer shift), so every w_k <= const * (true state at depth 2+k).  If A_lo w >= L*w on every
         cell and in rho, then T w >= L*w, T^n w >= L^n w, and |R_d| >= c_0 L^d.
  upper: u_0 = w + 1, u_(k+1) = floor(A_up u_k / 2^s_k) + 1 > 0.  If A_up u <= U*u everywhere, then
         T u <= U*u and, the true state being bounded and u >= 1, |R_d| <= C_0 U^d.
usage:  cert_exact.py M NT ITERS [upper=1]
"""
import sys, time, json, hashlib
import numpy as np
from fractions import Fraction as Fr
from math import lcm

I64MAX = 2**62          # we assert every intermediate integer stays below this
TARGET_BITS = 30        # state values kept in (2^(b-1), 2^b], b = min(30, what int64 allows; set in Grid)

class Profile:
    """c(th,x) = min(3/4, c0 + ca*x + ct*th);  g(th,x) = max(0, g0 + ga*x + gt*th);
       root clip min(3/4, r0 + ra*x), root gate max(0, q0 + qa*x)."""
    def __init__(s, c0, ca, ct, g0, ga, gt, r0, ra, q0=0, qa=0):
        s.q = dict(c0=Fr(c0), ca=Fr(ca), ct=Fr(ct), g0=Fr(g0), ga=Fr(ga), gt=Fr(gt),
                   r0=Fr(r0), ra=Fr(ra), q0=Fr(q0), qa=Fr(qa))
        s.Dp = lcm(4, *[v.denominator for v in s.q.values()])

PROFILES = {
    # the proposal's memory-2 rational profile (REPORT.md section 4.1), checked against the text
    'm2': Profile('11/40', '1417/1000', '-27/1000', '8/125', '-11/30', '-4/25', '31/100', '121/100'),
    # the team's two-type gated tower written as a context-free memory-2 tower (ct = gt = 0):
    # inner type B: f = -2323/10000 + 178x/125, g = max(0, 1/42 - 9x/50); root type A: f = -187/1000 + 299x/250
    'two': Profile(Fr(1, 2) - Fr(2323, 10000), '178/125', 0, '1/42', '-9/50', 0,
                   Fr(1, 2) - Fr(187, 1000), '299/250'),
}

class Grid:
    def __init__(s, prof, M, NT):
        assert (2*M) % NT == 0
        s.M, s.NT, s.K = M, NT, (2*M)//NT
        s.N, s.Np = 3*M, 4*M
        s.Dp = prof.Dp; s.D = s.Dp*s.Np
        D = s.D
        s.CAP, s.HALF, s.QUART = 3*D//4, D//2, D//4
        assert 4*s.CAP == 3*D and 2*s.HALF == D and 4*s.QUART == D
        def num(v):   # integer numerator over D of the constant term, and integer slope over D per index
            w = v*s.Dp
            assert w.denominator == 1
            return int(w)
        q = prof.q
        # value of an affine form a0 + a1*x + a2*th at x = jx/N', th = jt/N' equals (A0 + A1*jx + A2*jt)/D
        s.cA = (num(q['c0'])*s.Np, num(q['ca']), num(q['ct']))
        s.gA = (num(q['g0'])*s.Np, num(q['ga']), num(q['gt']))
        s.rA = (num(q['r0'])*s.Np, num(q['ra']), 0)
        s.qA = (num(q['q0'])*s.Np, num(q['qa']), 0)
        # largest state size 2^b such that every row value (at most 4*Dp*N*2^b) stays below 2^62
        s.bits = min(TARGET_BITS, 62 - 2 - (s.Dp*s.N).bit_length())
        s.jl = np.arange(2*M, dtype=np.int64)        # lower x-cells
        s.ju = np.arange(M, dtype=np.int64)          # upper cells, u in [ju/N', (ju+1)/N')
        s.ctx_l = s.jl // s.K
        s.ctx_u = s.ju // s.K

    def aff(s, A, j, i, sup):
        """inf (sup=False) or sup over x in [j,j+1]/N', th in [iK,(i+1)K]/N' of the affine form, times D"""
        A0, A1, A2 = A
        f = np.maximum if sup else np.minimum
        v = A0 + f(A1*j, A1*(j + 1))
        if i is not None and A2 != 0:
            v = v + (max if sup else min)(A2*i*s.K, A2*(i + 1)*s.K)
        return v

    def clipgate(s, j, i, root):
        cA, gA = (s.rA, s.qA) if root else (s.cA, s.gA)
        ci = np.minimum(s.CAP, s.aff(cA, j, i, False)); cs = np.minimum(s.CAP, s.aff(cA, j, i, True))
        gi = np.maximum(0, s.aff(gA, j, i, False)); gs = np.maximum(0, s.aff(gA, j, i, True))
        return ci, cs, gi, gs

def F(pre, rows, Y, Dp):
    """D * int_0^{Y/D} of the step function whose prefix sums (in cells) are pre[row]; exact integers"""
    k = Y // Dp; o = Y - k*Dp
    p0 = pre[rows, k]; p1 = pre[rows, k + 1]
    return Dp*p0 + o*(p1 - p0)

def rows_for(g, pre, rho, i, root, low):
    """the 3M row values D*(A v) for context cell i (or the root), lower or upper operator"""
    Dp = g.Dp
    out = np.empty(g.N, dtype=np.int64)
    # lower rows: x in x-cell j < 2M, child context = x (context cell j // K)
    ci, cs, gi, gs = g.clipgate(g.jl, i, root)
    a, b = (gs, ci) if low else (gi, cs)
    val = F(pre, g.ctx_l, b, Dp) - F(pre, g.ctx_l, np.minimum(a, b), Dp)
    out[:2*g.M] = np.where(b > a, val, 0)
    # upper rows: u in u-cell ju, child context = u (context cell ju // K)
    ci, cs, gi, gs = g.clipgate(g.ju, i, root)
    if low:
        Phi = np.clip(2*gi - 2*cs + g.D, 0, g.HALF)
        wlo = np.maximum(cs, g.HALF + gs); whi = np.minimum(ci + g.QUART, g.CAP)
    else:
        Phi = np.clip(2*gs - 2*ci + g.D, 0, g.HALF)
        wlo = np.maximum(ci, g.HALF + gi); whi = np.minimum(cs + g.QUART, g.CAP)
    cont = F(pre, g.ctx_u, whi, Dp) - F(pre, g.ctx_u, np.minimum(wlo, whi), Dp)
    cont = np.where(whi > wlo, cont, 0)
    assert int(Phi.max())*int(rho) < I64MAX
    out[2*g.M:] = Phi*np.int64(rho) + 2*cont
    return out

def prefix(B, Dp):
    NT, N = B.shape
    assert int(B.min()) >= 0
    pre = np.zeros((NT, N + 2), dtype=np.int64)
    np.cumsum(B, axis=1, out=pre[:, 1:N + 1])
    pre[:, N + 1] = pre[:, N]
    assert 4*Dp*int(pre[:, N].max()) < I64MAX
    return pre

def apply(g, st, low):
    r, B, rho = st
    pre = prefix(B, g.Dp)
    assert 4*g.Dp*int(r.sum()) < I64MAX
    Bn = np.empty_like(B)
    for i in range(g.NT):
        Bn[i] = rows_for(g, pre, rho, i, False, low)
    rn = rows_for(g, pre, rho, None, True, low)
    rhon = int(g.Dp)*int(r.sum())
    del pre
    return rn, Bn, rhon

def ratio_extremes(g, st, new):
    """min and max over all cells (and rho) of new/(D*old); old must be > 0 everywhere"""
    r, B, rho = st; rn, Bn, rhon = new
    assert int(r.min()) > 0 and int(B.min()) > 0 and rho > 0
    mn = min(float((rn/r).min()), float((Bn/B).min()), rhon/rho)
    mx = max(float((rn/r).max()), float((Bn/B).max()), rhon/rho)
    return mn/g.D, mx/g.D

def renorm(new, up, bits):
    rn, Bn, rhon = new
    m = max(int(rn.max()), int(Bn.max()), int(rhon))
    sh = max(0, m.bit_length() - bits + 1)
    if up:
        return (rn >> sh) + 1, (Bn >> sh) + 1, (int(rhon) >> sh) + 1
    return rn >> sh, Bn >> sh, int(rhon) >> sh

def seed(g):
    t = 2**(g.bits - 1)
    r = np.zeros(g.N, dtype=np.int64); r[:2*g.M] = t
    B = np.zeros((g.NT, g.N), dtype=np.int64); B[:, :2*g.M] = t
    return r, B, t

def exact_check(g, st, new, L, low):
    """exact integer verification that new >= L*D*old (low) or new <= L*D*old (not low) on every cell,
    L a Fraction.  Float ratios decide the clear cases; the near cases are redone in Python integers."""
    r, B, rho = st; rn, Bn, rhon = new
    p, q = L.numerator, L.denominator
    bad = 0; redo = 0
    for num, den in ((rn, r), (Bn.ravel(), B.ravel())):
        # float ratio has relative error < 1e-15 (two int->float roundings, one product, one quotient)
        rat = num/(den*float(g.D))
        near = np.nonzero(rat < float(L)*(1 + 1e-12))[0] if low else np.nonzero(rat > float(L)*(1 - 1e-12))[0]
        redo += near.size
        for k in near.tolist():
            a = int(num[k])*q; b = p*g.D*int(den[k])
            if (low and a < b) or ((not low) and a > b): bad += 1
    a = int(rhon)*q; b = p*g.D*int(rho)
    if (low and a < b) or ((not low) and a > b): bad += 1
    return bad, redo

def digest(st):
    h = hashlib.sha256()
    h.update(np.ascontiguousarray(st[0]).tobytes()); h.update(np.ascontiguousarray(st[1]).tobytes())
    h.update(str(int(st[2])).encode())
    return h.hexdigest()

def run(name, M, NT, iters, do_upper=True, log=sys.stdout):
    g = Grid(PROFILES[name], M, NT)
    t0 = time.time()
    st = seed(g)
    res = dict(profile=name, M=M, NT=NT, x_mesh=f"1/{g.Np}", context_mesh=f"{g.K}/{g.Np}", iters=iters, D=g.D, state_bits=g.bits)
    for k in range(iters):
        new = apply(g, st, True)
        if k >= iters - 3 or (k + 1) % 10 == 0:
            if int(st[0].min()) > 0 and int(st[1].min()) > 0:
                mn, mx = ratio_extremes(g, st, new)
                print(f"  low it {k+1:3d}: A_lo w / w in [{mn:.12f}, {mx:.12f}]   t={time.time()-t0:.0f}s", file=log, flush=True)
        st = renorm(new, False, g.bits)
    new = apply(g, st, True)
    mn, mx = ratio_extremes(g, st, new)
    L = Fr(int(mn*1e9) - 1, 10**9)            # rational at least 1e-9 below the float minimum
    bad, redo = exact_check(g, st, new, L, True)
    res.update(lower_float=mn, lower_certified=str(L), lower_certified_decimal=float(L), lower_exact_failures=bad,
               lower_cells_redone_exactly=redo, lower_vector_sha256=digest(st),
               lower_vector_min=int(min(st[0].min(), st[1].min(), st[2])))
    print(json.dumps(res), file=log, flush=True)
    if do_upper:
        su = (st[0] + 1, st[1] + 1, int(st[2]) + 1)
        for k in range(iters):
            new = apply(g, su, False)
            if k >= iters - 3 or (k + 1) % 10 == 0:
                mn_u, mx_u = ratio_extremes(g, su, new)
                print(f"  up  it {k+1:3d}: A_up u / u in [{mn_u:.12f}, {mx_u:.12f}]   t={time.time()-t0:.0f}s", file=log, flush=True)
            su = renorm(new, True, g.bits)
        new = apply(g, su, False)
        mn_u, mx_u = ratio_extremes(g, su, new)
        U = Fr(int(mx_u*1e9) + 2, 10**9)
        bad_u, redo_u = exact_check(g, su, new, U, False)
        res.update(upper_float=mx_u, upper_certified=str(U), upper_certified_decimal=float(U),
                   upper_exact_failures=bad_u, upper_cells_redone_exactly=redo_u, upper_vector_sha256=digest(su))
    res['seconds'] = round(time.time() - t0, 1)
    print(json.dumps(res), file=log, flush=True)
    return res

if __name__ == '__main__':
    name = sys.argv[1]; M = int(sys.argv[2]); NT = int(sys.argv[3]); iters = int(sys.argv[4])
    up = len(sys.argv) < 6 or sys.argv[5] == '1'
    run(name, M, NT, iters, up)
