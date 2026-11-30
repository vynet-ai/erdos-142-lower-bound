"""A rational spline subeigenvector with exact quadratic positivity between every knot."""
from argparse import ArgumentParser
from bisect import bisect_right
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
from math import log,sqrt
import json

O=Q(0);H=Q(1,2);U=Q(3,4)
def cuts(lo,hi,lines,axis,knots):
    points={lo,hi,*knots}
    for (b,c),(e,f) in combinations(lines,2):
        if c!=f:points.add((e-b)/(c-f))
    for b,c in lines:
        if c:points.update((s-b)/c for s in axis)
    return sorted(x for x in points if lo<=x<=hi)

def setup(par,n):
    t,a,b,c=par
    low=[(O,O),(U,O),(b,c),(H+t,a)]
    up=[(O,O),(H,O),(2*t-a,2*a),(H+2*t-a,2*a),(2*b-c,2*c)]
    meshL=[Q(i,n) for i in range(n//2+1)]
    meshU=[Q(i,n) for i in range(n//2,3*n//4+1)]
    KL=cuts(O,H,low,meshL+meshU,meshL);KU=cuts(H,U,up,[2*(z-H) for z in meshU],meshU)
    return meshL,meshU,KL,KU

def terms(p,x,up):
    t,a,b,c=p
    if not up:
        lo=min(U,max(O,b+c*x));hi=max(lo,min(U,H+t+a*x))
        return lo,hi,1,O
    u=x-H;l=2*t+2*a*u;r=l+H;g=2*max(O,b+c*u)
    free=max(O,min(r,g)-l)
    v=min(H,max(O,l,g));w=max(v,min(r,H))
    return H+v/2,H+w/2,2,free

class Profile:
    def __init__(self,lo,up,lowvals,upvals):
        self.knots=lo+up[1:];self.start=lowvals[:-1]+upvals[:-1];self.end=lowvals[1:]+upvals[1:]
        self.cum=[O]
        for x,y,v,w in zip(self.knots,self.knots[1:],self.start,self.end):self.cum.append(self.cum[-1]+(y-x)*(v+w)/2)
        self.lowend=lowvals[-1]
    def evaluate(self,x,primitive=False,up=False):
        if primitive and x==U:return self.cum[-1]
        if not primitive and x==H and not up:return self.lowend
        i=min(len(self.start)-1,bisect_right(self.knots,x)-1)
        l,r=self.knots[i:i+2];v=self.start[i];diff=(self.end[i]-v)*(x-l)/(r-l)
        return self.cum[i]+(x-l)*(v+diff/2) if primitive else v+diff

def verify(obj):
    par=list(map(Q,obj['coefficients']));n=obj['n'];lam=Q(obj['lambda']);c=Q(obj['scalar'])
    lo,up,KL,KU=setup(par,n)
    assert len(obj['lower_nodes'])==len(lo) and len(obj['upper_nodes'])==len(up)
    P=Profile(lo,up,list(map(Q,obj['lower_nodes'])),list(map(Q,obj['upper_nodes'])))
    assert min(P.start+P.end+[c])>0 and P.cum[-1]>=lam*c
    counts=[];vertex=0
    for domain,B in [(False,KL),(True,KU)]:
        def diff(x):
            l,r,sg,z=terms(par,x,domain)
            return sg*(P.evaluate(r,True)-P.evaluate(l,True))+z*c-lam*P.evaluate(x,up=domain)
        y=diff(B[0]);assert y>=0
        for x,X in zip(B,B[1:]):
            Y=diff(X);m=diff((x+X)/2);q=2*m-(y+Y)/2
            assert Y>=0 and (q>=0 or q*q<=y*Y),(x,X,float(y),float(Y),float(q))
            if q<0:vertex+=1
            y=Y
        counts.append(len(B)-1)
    print('exact spline PASS',counts,'negative cross-coefficients',vertex,'lambda',lam,'C',2*sqrt(-2*log(float(lam))),flush=True)

def discover(par,n,lam):
    import numpy as np
    lo,up,_,_=setup(par,n);nL=len(lo);sites=lo+up;grid=np.array(list(map(float,lo+up[1:])))
    l,r,s,z=np.array([[float(a) for a in terms(par,x,i>=nL)] for i,x in enumerate(sites)]).T
    def coeff(xs):
        i=np.minimum(len(grid)-2,np.searchsorted(grid,xs,side='right')-1);f=(xs-grid[i])*n
        return i,f
    ll,fl=coeff(l);rr,fr=coeff(r);v=np.ones(len(sites));c=1
    for _ in range(80):
        start=np.r_[v[:nL-1],v[nL:-1]];end=np.r_[v[1:nL],v[nL+1:]];cum=np.r_[0,np.cumsum(start+end)/(2*n)]
        def F(i,f):return cum[i]+(start[i]+f*(end[i]-start[i])/2)*f/n
        new=s*(F(rr,fr)-F(ll,fl))+z*c;scale=max(new.max(),cum[-1]);v=new/scale;c=cum[-1]/scale
    print('nodal scalar rate estimate',scale,flush=True)
    D=10**12;val=list(map(int,np.rint(D*v)))
    return dict(n=n,coefficients=list(map(str,par)),lambda_=str(lam),scalar=round(D*c),lower_nodes=val[:nL],upper_nodes=val[nL:])
if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--n',type=int,default=1200);p.add_argument('--t',default='-91/400');p.add_argument('--a',default='7/5');p.add_argument('--b',default='1/48');p.add_argument('--c',default='-1/4');p.add_argument('--lam',default='55935/100000');p.add_argument('--file');p.add_argument('--out');a=p.parse_args()
    if a.file:verify(json.loads(Path(a.file).read_text()))
    else:
        assert a.n%4==0 and 40<=a.n<=6000
        obj=discover(list(map(Q,[a.t,a.a,a.b,a.c])),a.n,Q(a.lam));obj['lambda']=obj.pop('lambda_')
        verify(obj)
        if a.out:Path(a.out).write_text(json.dumps(obj,separators=(',',':'))+'\n')
