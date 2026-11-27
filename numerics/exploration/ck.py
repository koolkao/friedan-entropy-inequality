# Sample C_K (n=2 curve) and L_K accurately; compute feasible nu-interval with lambda=0
import numpy as np, sys
from scipy.optimize import brentq
def eta(t): 
    t=np.asarray(t,float); return np.where(t>0,-t*np.log(np.where(t>0,t,1)),0.0)
def Kf(u,v,a): return u**a*v**(1-a)+(1-u)**a*(1-v)**(1-a)
def T(u,v,a,K):
    w=u**a*v**(1-a)
    wl=np.where(w>0,w*np.log(K/np.where(w>0,w,1)),0.0)
    return a*eta(u)+(1-a)*eta(v)-K*wl
def logit_grid(N,lo=-40):
    t=np.linspace(lo,-lo,N); return 1/(1+np.exp(-t))
def curve(a,K,N=2000):
    P=[]
    for u in logit_grid(N,-60):
        # roots v in (0,u) and (u,1)
        F=lambda v: Kf(u,v,a)-K
        if F(u)>0:
            if F(0.0)<0: 
                try: P.append((u,brentq(F,0.0,u,xtol=1e-300,rtol=1e-15)))
                except: pass
            if F(1.0)<0:
                try: P.append((u,brentq(F,u,1.0,xtol=1e-300,rtol=1e-15)))
                except: pass
    for v in logit_grid(N,-60):
        F=lambda u: Kf(u,v,a)-K
        if F(v)>0:
            if F(0.0)<0:
                try: P.append((brentq(F,0.0,v,xtol=1e-300,rtol=1e-15),v))
                except: pass
            if F(1.0)<0:
                try: P.append((brentq(F,v,1.0,xtol=1e-300,rtol=1e-15),v))
                except: pass
    # corners
    P += [(K**(1/a),1.0),(1.0,K**(1/(1-a))),(0.0,1-K**(1/(1-a))),(1-K**(1/a),0.0)]
    P=np.array(P); return P[:,0],P[:,1]
def nu_interval(a,K,lam=0.0,N=2000):
    u,v=curve(a,K,N); w=u**a*v**(1-a)
    G=T(u,v,a,K)+lam*(u-w/K); B=v-w/K
    lo=np.max(np.where(B>0,-G/np.where(B>0,B,1),-np.inf))
    hi=np.min(np.where(B<0,-G/np.where(B<0,B,-1),np.inf))
    return lo,hi
if __name__=="__main__":
    for a in [0.5,0.45,0.4,0.3,0.2,0.1,0.05,0.02]:
        row=[]
        for K in [0.999,0.99,0.9,0.7,0.5,0.3,0.1,0.01]:
            lo,hi=nu_interval(a,K,0.0,800)
            row.append(f"K={K}:[{lo:.4g},{hi:.4g}]")
        print("a=",a," ".join(row),flush=True)
