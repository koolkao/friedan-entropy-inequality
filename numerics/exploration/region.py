import numpy as np, sys
from scipy.optimize import linprog
from cand import sample, g, c
def region(a,K,N=100):
    x,y=sample(a,K,N); z=x**a*y**(1-a)
    F=g(x,y,a,K,0,0); A=x-z/K; B=y-z/K
    m=np.isfinite(F); F,A,B=F[m],A[m],B[m]
    Aub=np.stack([-A,-B],1)
    out={}
    for name,cv in [('mu_min',[1,0]),('mu_max',[-1,0]),('nu_min',[0,1]),('nu_max',[0,-1])]:
        r=linprog(cv,A_ub=Aub,b_ub=F,bounds=[(-5,5),(-5,5)],method='highs')
        out[name]=r.x if r.status==0 else None
    # nu-range at mu=0 
    for name,cv in [('nu_min@mu0',[0,1]),('nu_max@mu0',[0,-1])]:
        r=linprog(cv,A_ub=Aub,b_ub=F,bounds=[(0,0),(-5,5)],method='highs')
        out[name]=r.x[1] if r.status==0 else None
    return out
for a in [0.5,0.3,0.1]:
    for K in [0.99,0.9,0.7,0.5,0.3,0.1]:
        o=region(a,K)
        print(a,K,{k:(np.round(v,5) if v is not None else None) for k,v in o.items()}, "cmax",round(c(a,K),5),round(c(1-a,K),5),flush=True)
