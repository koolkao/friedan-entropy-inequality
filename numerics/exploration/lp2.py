# Lagrangian relaxation test: for given (alpha,K), find mu,nu s.t.
# g(x,y) = f(x,y;K) + mu (x - z/K) + nu (y - z/K) >= 0 on F_K
# f = a x log(1/x) + (1-a) y log(1/y) - K z log(K/z),  z = x^a y^(1-a)
# F_K = {z <= K <= z + (1-x)^a (1-y)^(1-a)}
import numpy as np, sys
from scipy.optimize import linprog
def axis(lo,N):
    return np.unique(np.concatenate([np.linspace(lo,-0.05,N), np.log1p(-np.logspace(-14,-0.0001,N//2))]))
def grid(a,K,N=400,lo=-14):
    sx=axis(min(lo/max(a,1e-9),-14)*1.0 if a>0 else lo,N); sy=axis(min(lo/max(1-a,1e-9),-14),N)
    LX,LY=np.meshgrid(sx,sy); x=np.exp(LX).ravel(); y=np.exp(LY).ravel()
    z=x**a*y**(1-a); H=(1-x)**a*(1-y)**(1-a)
    m=(z<=K)&(K<=z+H)
    return x[m],y[m],z[m]
def f(x,y,z,a,K):
    return a*x*np.log(1/x)+(1-a)*y*np.log(1/y)-K*z*np.log(K/z)
def solve(a,K,N=400):
    x,y,z=grid(a,K,N)
    if len(x)==0: return None
    F=f(x,y,z,a,K); A=x-z/K; B=y-z/K; w=x+y
    # max t s.t. F + mu A + nu B >= t w   ->  -mu A - nu B + t w <= F
    c=[0,0,-1]
    Aub=np.stack([-A,-B,w],1)
    r=linprog(c,A_ub=Aub,b_ub=F,bounds=[(-50,50),(-50,50),(None,None)],method='highs')
    mu,nu,t=r.x
    g=F+mu*A+nu*B; i=np.argmin(g/w)
    return t,mu,nu,(x[i],y[i]),len(x), (F/w).min()
if __name__=="__main__":
    for a in [0.5,0.3,0.1,0.05]:
        for K in [0.95,0.8,0.6,0.4,0.2,0.05]:
            r=solve(a,K,int(sys.argv[1]) if len(sys.argv)>1 else 200)
            if r: print(f"a={a} K={K} t*={r[0]:.3e} mu={r[1]:.4f} nu={r[2]:.4f} argmin={r[3][0]:.3g},{r[3][1]:.3g} npts={r[4]} noMult={r[5]:.3e}",flush=True)
