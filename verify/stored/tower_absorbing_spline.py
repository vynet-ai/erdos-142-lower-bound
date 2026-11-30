"""Certify the combined two-type, two-sided signed tower with positive linear splines."""
import argparse
from fractions import Fraction as Q
import json
import math
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'constructions'))
import tower_linear_profile as spline


def verify(obj):
    n=obj['mesh']; lam=Q(obj['lower_rate'])
    assert 40<=n<=9000 and n%4==0 and 0<lam<1
    assert len(obj['types'])==2
    profiles=[]; data=[]
    for record in obj['types']:
        par=list(map(Q,record['parameters']))
        assert len(par)==4
        t,a,g,s=par
        assert -Q(1,2)<t<0<a and 0<=g<Q(1,4) and s<=0
        low,up,edgesL,edgesU=spline.setup(par,n)
        left=list(map(Q,record['lower'])); right=list(map(Q,record['upper']))
        assert len(left)==len(low) and len(right)==len(up)
        c=Q(record['scalar'])
        assert min([c,*left,*right])>0
        prof=spline.Profile(low,up,left,right)
        assert prof.cum[-1]>=lam*c
        profiles.append((prof,c))
        data.append((par,edgesL,edgesU))
    ref=profiles[1][0]; free=profiles[0][1]
    counts=[]; small=None
    for (own,_),(p,edgesL,edgesU) in zip(profiles,data):
        per=[]
        for angular,boundaries in [(False,edgesL),(True,edgesU)]:
            def residual(x):
                l,r,sign,f=spline.terms(p,x,angular)
                return sign*(ref.evaluate(r,True)-ref.evaluate(l,True))+f*free-lam*own.evaluate(x,up=angular)
            y=residual(boundaries[0])
            for l,r in zip(boundaries,boundaries[1:]):
                z=residual(r); mid=residual((l+r)/2)
                mix=2*mid-(y+z)/2
                assert min(y,z)>=0 and (mix>=0 or mix**2<=y*z),(l,r,y,z,mix)
                if small is None or min(y,z,mix)<small: small=min(y,z,mix)
                y=z
            per.append(len(boundaries)-1)
        counts.append(per)
    return dict(mesh=n,quadratic_segments=counts,scalar_inequalities=2,lambda_lower=str(lam),
                leading_coefficient_upper=2*math.sqrt(-2*math.log(float(lam))),
                smallest_bernstein_coefficient=str(small))


def approximate(n,parameters, iterations, want_nodes=False):
    import numpy as np
    low=n//2; up=n//4
    knots=np.arange(3*n//4+1)/n
    lower=knots[:low+1]
    u=knots[low:]-.5
    sites=len(lower)+len(u)
    tables=[]
    for t,a,g,s in parameters:
        if abs(t+.23)>.23 or not .05<a<4 or not 0<=g<.24 or not -8<=s<=0: return .4
        lo=np.clip(g+s*lower,0,.75)
        hi=np.maximum(lo,np.clip(.5+t+a*lower,0,.75))
        h=2*t+2*a*u
        gate=2*np.maximum(0,g+s*u)
        free=np.maximum(0,np.minimum(h+.5,gate)-h)
        ell=np.clip(np.maximum(gate,h),0,.5)
        r=np.maximum(ell,np.minimum(h+.5,.5))
        bds=np.r_[lo,hi,.5+ell/2,.5+r/2]*n
        k=np.minimum(bds.astype(int),len(knots)-2)
        tables.append((k,bds-k,free))
    v=np.ones((2,sites)); c=np.ones(2)
    for _ in range(iterations):
        start=np.concatenate([v[:,:low],v[:,low+1:-1]],axis=1)
        end=np.concatenate([v[:,1:low+1],v[:,low+2:]],axis=1)
        cum=np.column_stack([np.zeros(2),np.cumsum(start+end,axis=1)/(2*n)])
        nv=[]
        for k,r,free in tables:
            z=cum[1,k]+(start[1,k]+r*(end[1,k]-start[1,k])/2)*r/n
            L=low+1; U=up+1
            nv.append(np.r_[z[L:2*L]-z[:L],2*(z[2*L+U:]-z[2*L:2*L+U])+free*c[0]])
        v=np.asarray(nv)+.25*v
        c=cum[:,-1]+.25*c
        mx=max(v.max(),c.max());v/=mx;c/=mx
    if want_nodes:return mx-.25,v,c
    return mx-.25


def search(n):
    import numpy as np
    from scipy.optimize import minimize
    bases=[[-.19,1.2,1/48,-.25],[-.233,1.43,1/48,-.25]]
    print('baseline',approximate(n,bases,65),flush=True)
    def opt(v):
        par=v.reshape(2,4)
        return -approximate(n,par,44)
    for start in [bases,[[-.191,1.21,.025,-.3],[-.23,1.43,.03,-.23]]]:
        sol=minimize(opt,np.asarray(start).reshape(8),method='Nelder-Mead',
                     options={'xatol':3e-6,'fatol':2e-10,'maxiter':1350})
        pp=sol.x.reshape(2,4)
        print('candidate',pp.tolist(),-sol.fun,approximate(n*4,pp,85),flush=True)


def discover(n,parameters,lam):
    import numpy as np
    p=[list(map(Q,s.split(','))) for s in parameters]
    approx,v,c=approximate(n,[list(map(float,a)) for a in p],150,True)
    low=n//2; scale=10**14
    obj=dict(mesh=n,lower_rate=str(lam),types=[])
    for pars,nodes,scalar in zip(p,v,c):
        iv=list(map(int,np.rint(scale*nodes)))
        obj['types'].append(dict(parameters=list(map(str,pars)),lower=iv[:low+1],upper=iv[low+1:],scalar=round(scale*scalar)))
    print('numerical potential',approx,file=sys.stderr)
    return obj


if __name__=='__main__':
    pa=argparse.ArgumentParser()
    pa.add_argument('--file'); pa.add_argument('--screen',action='store_true')
    pa.add_argument('--n',type=int,default=1200);pa.add_argument('--lam');pa.add_argument('--type',action='append')
    pa.add_argument('--out')
    a=pa.parse_args()
    if a.screen:search(a.n)
    else:
        obj=json.loads(Path(a.file).read_text()) if a.file else discover(a.n,a.type,Q(a.lam))
        print(json.dumps(verify(obj),indent=2),flush=True)
        if a.out:Path(a.out).write_text(json.dumps(obj,separators=(',',':'))+'\n')
