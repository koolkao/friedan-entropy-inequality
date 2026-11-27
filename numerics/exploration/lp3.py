# Boundary-aware LP for the multiplier relaxation.
import numpy as np, sys
from scipy.optimize import linprog
def logit_axis(lo_log, N):
    # points in (0,1): small side log-spaced down to exp(lo_log), near-1 side 1-10^-k
    a=np.exp(np.linspace(lo_log,np.log(0.5),N))
    b=1-np.exp(np.linspace(np.log(0.5),-36,N))
    return np.unique(np.concatenate([a,b,[1.0]]))
def feas(x,y,a,K):
    z=x**a*y**(1-a); H=(1-x)**a*(1-y)**(1-a)
    return np.minimum(K-z, z+H-K)   # >=0 iff feasible
def points(a,K,N=300):
    xs=logit_axis(-30/a,N); ys=logit_axis(-30/(1-a),N)
    P=[]
    for x in xs:
        v=feas(x,ys,a,K)
        ok=v>=0
        P.append(np.stack([np.full(ok.sum(),x),ys[ok]],1))
        # bisection on sign changes
        idx=np.where(ok[1:]!=ok[:-1])[0]
        for i in idx:
            lo,hi=ys[i],ys[i+1]; flo=ok[i]
            for _ in range(60):
                m=0.5*(lo+hi) if hi/lo<4 else np.sqrt(lo*hi)
                if (feas(x,np.array([m]),a,K)[0]>=0)==flo: lo=m
                else: hi=m
            P.append(np.array([[x, lo if flo else hi]]))
    # same with roles swapped (boundary along x for each y)
    for y in ys:
        v=feas(xs,y,a,K); ok=v>=0
        idx=np.where(ok[1:]!=ok[:-1])[0]
        for i in idx:
            lo,hi=xs[i],xs[i+1]; flo=ok[i]
            for _ in range(60):
                m=0.5*(lo+hi) if hi/lo<4 else np.sqrt(lo*hi)
                if (feas(np.array([m]),y,a,K)[0]>=0)==flo: lo=m
                else: hi=m
            P.append(np.array([[lo if flo else hi, y]]))
    P=np.concatenate(P); 
    P=P[feas(P[:,0],P[:,1],a,K)>=-1e-15]
    return P[:,0],P[:,1]
def xlogx(x): return np.where(x>0, x*np.log(np.where(x>0,x,1)),0.0)
def solve(a,K,N=300,box=5):
    x,y=points(a,K,N); z=x**a*y**(1-a)
    F=-a*xlogx(x)-(1-a)*xlogx(y)-K*z*np.log(K/z)
    A=x-z/K; B=y-z/K; w=np.ones_like(x)
    r=linprog([0,0,-1],A_ub=np.stack([-A,-B,w],1),b_ub=F,bounds=[(-box,box),(-box,box),(None,None)],method='highs')
    mu,nu,t=r.x
    g=F+mu*A+nu*B; i=np.argmin(g)
    return t,mu,nu,(x[i],y[i]),len(x)
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 200
    for a in [0.5,0.3,0.1,0.05,0.01]:
        for K in [0.99,0.9,0.7,0.5,0.3,0.1,0.01]:
            t,mu,nu,am,n=solve(a,K,N)
            print(f"a={a} K={K} t*={t:.3e} mu={mu:.3e} nu={nu:.3e} argmin=({am[0]:.3g},{am[1]:.6g}) n={n}",flush=True)
