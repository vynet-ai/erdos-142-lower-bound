"""Two-sided continuum certificate using positive splines at all primary gate breakpoints."""
import argparse
from fractions import Fraction as Q
import json
from math import ceil, floor, log, sqrt
from pathlib import Path
from tower_absorbing_spline import spline

O,H,U=Q(0),Q(1,2),Q(3,4)
PARAMETERS=[[-Q(187,1000),Q(299,250),O,O],[-Q(2323,10000),Q(178,125),Q(1,42),-Q(9,50)]]


def faces(par):
    t,a,b,c=par
    return ([(O,O),(U,O),(b,c),(H+t,a)],
            [(O,O),(H,O),(2*t-a,2*a),(H+2*t-a,2*a),(2*b-c,2*c)])


def knots(n):
    assert 40<=n<=10000 and not n%4
    low={Q(i,n) for i in range(n//2+1)}
    up={Q(i,n) for i in range(n//2,3*n//4+1)}
    for par in PARAMETERS:
        fl,fu=faces(par)
        low.update(spline.cuts(O,H,fl,[O,H,U],[]))
        up.update(spline.cuts(H,U,fu,[O,H],[]))
    return sorted(low),sorted(up)


def discover(n):
    import numpy as np
    low,up=knots(n)
    grid=np.array(list(map(float,low+up[1:])))
    lengths=np.diff(grid)
    low_size=len(low); input_tables=[]
    for par in PARAMETERS:
        args=[spline.terms(par,x,angular) for angular,xs in [(False,low),(True,up)] for x in xs]
        l,r,k,f=np.array([[float(q) for q in row] for row in args]).T
        def indexes(y):
            i=np.minimum(len(grid)-2,np.searchsorted(grid,y,side='right')-1)
            return i,(y-grid[i])/lengths[i]
        input_tables.append((indexes(l),indexes(r),k,f))
    v=np.ones((2,len(low)+len(up))); c=np.ones(2)
    for _ in range(140):
        left=np.c_[v[:,:low_size-1],v[:,low_size:-1]]
        right=np.c_[v[:,1:low_size],v[:,low_size+1:]]
        prim=np.c_[np.zeros(2),np.cumsum((left+right)*lengths/2,axis=1)]
        def F(i,r):
            return prim[1,i]+lengths[i]*r*(left[1,i]+r*(right[1,i]-left[1,i])/2)
        nv=np.array([k*(F(*b)-F(*a))+f*c[0] for a,b,k,f in input_tables])
        v=nv+v*.25; c=prim[:,-1]+c*.25
        scalar=max(c.max(),v.max())
        v/=scalar; c/=scalar
    return dict(mesh=n,values=[list(map(int,np.rint(row*10**14))) for row in v],scalars=list(map(int,np.rint(c*10**14))))


def verify(cert):
    n=cert['mesh']
    L,B=knots(n)
    assert len(cert['values'])==len(cert['scalars'])==2
    ps=[]
    for vals,c in zip(cert['values'],cert['scalars']):
        assert len(vals)==len(L)+len(B) and min(vals+[c])>0
        ps.append(spline.Profile(L,B,vals[:len(L)],vals[len(L):]))
    ratios=[p.cum[-1]/c for p,c in zip(ps,cert['scalars'])]
    lo=min(ratios);hi=max(ratios);counts=[]
    for par,p in zip(PARAMETERS,ps):
        fl,fu=faces(par)
        cuts=[spline.cuts(O,H,fl,L+B,L),spline.cuts(H,U,fu,[2*(x-H) for x in B],B)]
        for angular,axis in enumerate(cuts):
            def row(x):
                l,r,k,w=spline.terms(par,x,angular)
                return k*(ps[1].evaluate(r,True)-ps[1].evaluate(l,True))+w*cert['scalars'][0],p.evaluate(x,up=angular)
            a,u=row(axis[0])
            for l,r in zip(axis,axis[1:]):
                b,v=row(r);m,_=row((l+r)/2)
                weights=[a/u,b/v,(4*m-a-b)/(u+v)]
                lo=min(lo,*weights); hi=max(hi,*weights)
                a,u=b,v
            counts.append(len(axis)-1)
    den=10**10
    lower=Q(floor(lo*den),den);upper=Q(ceil(hi*den),den)
    return dict(mesh=n,knots=[len(L),len(B)],segments=counts,scalar_rows=2,
                lambda_lower=str(lower),lambda_upper=str(upper),
                lambda_interval=[float(lower),float(upper)],integer_coefficient_upper=2*sqrt(-2*log(float(lower))))


if __name__=='__main__':
    pa=argparse.ArgumentParser()
    pa.add_argument('--file');pa.add_argument('--n',type=int,default=2400);pa.add_argument('--out')
    ar=pa.parse_args()
    cert=json.loads(Path(ar.file).read_text()) if ar.file else discover(ar.n)
    print(json.dumps(verify(cert),indent=2),flush=True)
    if ar.out:Path(ar.out).write_text(json.dumps(cert,separators=(',',':'))+'\n')
