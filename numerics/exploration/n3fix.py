# Compare min D over 2-atom vs 3-atom configurations at fixed (alpha,K), s-parametrization
import numpy as np
from scipy.optimize import minimize, brentq
def eta(t): return -t*np.log(t) if t>0 else 0.0
def Dz(S,a,K):
    S=np.asarray(S); p=K*np.exp((1-a)*S); q=K*np.exp(-a*S)
    M=np.stack([np.ones_like(S),p,q])
    if len(S)==3:
        try: Z=np.linalg.solve(M,np.ones(3))
        except: return np.inf
    else:
        # 2 atoms: need (1,1) on segment: solve Z1+Z2=1, Z1 p1+Z2 p2=1 and check q
        Z1=(1-p[1])/(p[0]-p[1]); Z=np.array([Z1,1-Z1])
        if abs(Z@q-1)>1e-9: return np.inf
    if (Z<0).any(): return np.inf
    c=a*p+(1-a)*q-K**2; e=a*p*np.log(p)+(1-a)*q*np.log(q)
    return sum(ci*eta(zi) for ci,zi in zip(c,Z))-(e*Z).sum()
def two_atom_min(a,K):
    # for s1>0 find s2<0 s.t. (1,1) on segment
    best=np.inf
    for s1 in np.linspace(1e-3,60,6000):
        p1=K*np.exp((1-a)*s1); q1=K*np.exp(-a*s1)
        def F(s2):
            p2=K*np.exp((1-a)*s2); q2=K*np.exp(-a*s2)
            # collinearity of (1,1),(p1,q1),(p2,q2)
            return (p1-1)*(q2-1)-(q1-1)*(p2-1)
        try:
            s2=brentq(F,-80,-1e-6)
        except: continue
        best=min(best,Dz([s1,s2],a,K))
    return best
rng=np.random.default_rng(3)
for a in [0.5,0.3,0.1]:
    for K in [0.95,0.8,0.5,0.2]:
        d2=two_atom_min(a,K)
        best3=np.inf
        for t in range(300):
            x0=np.sort(rng.normal(0,8,3))
            r=minimize(lambda S: Dz(np.sort(S),a,K),x0,method='Nelder-Mead',options={'maxiter':3000,'xatol':1e-10,'fatol':1e-14})
            if r.fun<best3: best3=r.fun; bs=np.sort(r.x)
        print(f"a={a} K={K} min2={d2:.6e} min3={best3:.6e} at s={bs.round(3)}",flush=True)
