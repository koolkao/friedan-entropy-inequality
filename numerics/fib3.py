# n=3 fiber-concavity: t = x cross y (so E_X t = E_Y t = 0). ratio R = Q/A, Q = A + K^2 m^2 - 2K^2 m E_Z[t log Z]
import numpy as np, mpmath as mp
from scipy.optimize import minimize
mp.mp.dps=60
def R_mp(x,y,a):
    x=[mp.mpf(v) for v in x]; y=[mp.mpf(v) for v in y]; a=mp.mpf(a)
    sx=sum(x); sy=sum(y); x=[v/sx for v in x]; y=[v/sy for v in y]
    t=[x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]
    z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z); Z=[v/K for v in z]
    EX=sum(xi*ti**2 for xi,ti in zip(x,t)); EY=sum(yi*ti**2 for yi,ti in zip(y,t)); EZ=sum(Zi*ti**2 for Zi,ti in zip(Z,t))
    A=a*EX+(1-a)*EY-K**2*EZ
    m=sum(Zi*ti for Zi,ti in zip(Z,t)); L=sum(Zi*ti*mp.log(Zi) for Zi,ti in zip(Z,t))
    Q=A+K**2*m**2-2*K**2*m*L
    return Q/A
def unpack(v):
    x=np.exp(v[0:3]); y=np.exp(v[3:6]); a=1/(1+np.exp(-v[6])); return x,y,a
rng=np.random.default_rng(5); best=(9,None)
for it in range(400):
    v0=np.concatenate([rng.normal(0,rng.choice([1,4,10]),6),[rng.normal(0,3)]])
    f=lambda v: float(R_mp(*unpack(v)))
    try:
        r=minimize(f,v0,method='Nelder-Mead',options={'maxiter':1500,'xatol':1e-8,'fatol':1e-12})
    except Exception as e: continue
    if r.fun<best[0]:
        best=(r.fun,unpack(r.x)); x,y,a=best[1]; print(it,"R",r.fun,"x",(x/x.sum()).round(6),"y",(y/y.sum()).round(6),"a",round(a,5),flush=True)
print("best",best)
