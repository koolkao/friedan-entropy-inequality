import numpy as np, sys
from scipy.optimize import linprog
from cand import sample, g, c
def solve(a,K,N=200):
    x,y=sample(a,K,N); z=x**a*y**(1-a)
    F=g(x,y,a,K,0,0); A=x-z/K; B=y-z/K; w=x+y
    m=np.isfinite(F)&(w>1e-300); x,y,F,A,B,w=x[m],y[m],F[m],A[m],B[m],w[m]
    r=linprog([0,0,-1],A_ub=np.stack([-A,-B,w],1),b_ub=F,bounds=[(-5,5),(-5,5),(None,None)],method='highs')
    mu,nu,t=r.x; G=F+mu*A+nu*B; i=np.argmin(G/w)
    return t,mu,nu,(x[i],y[i])
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 150
    for a in [0.5,0.4,0.3,0.2,0.1,0.05,0.02,0.01]:
        for K in [0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1,0.03,0.01]:
            t,mu,nu,am=solve(a,K,N)
            print(f"a={a} K={K} t*={t:.3e} mu={mu:.3e} (cmax {c(a,K):.2e}) nu={nu:.3e} (cmax {c(1-a,K):.2e}) argmin=({am[0]:.4g},{am[1]:.4g})",flush=True)
