import mpmath as mp, numpy as np
from scipy.optimize import minimize
mp.mp.dps=40
def phi_mp(x,y,a):
    z=x**a*y**(1-a); K=z+(1-x)**a*(1-y)**(1-a)
    return -a*x*mp.log(x)-(1-a)*y*mp.log(y)-K*z*mp.log(K/z)
def phi(x,y,a):
    z=x**a*y**(1-a); K=z+(1-x)**a*(1-y)**(1-a)
    return -a*x*np.log(x)-(1-a)*y*np.log(y)-K*z*np.log(K/z)
def minoff(a):
    # min over (x near 1, y near 0) region in log coords: x=1-e^{-u}, y=e^{-v}
    best=(1,None)
    for u in np.linspace(1,40,80):
        for v in np.linspace(1,40,80):
            val=phi(1-np.exp(-u),np.exp(-v),a)
            if val<best[0]: best=(val,(u,v))
    f=lambda t: float(phi_mp(1-mp.e**(-mp.mpf(t[0])),mp.e**(-mp.mpf(t[1])),mp.mpf(a)))
    r=minimize(f,best[1],method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-30,'maxiter':4000})
    return r.fun,r.x
for a in [0.3,0.31,0.32,0.33,0.333,0.34,0.35,0.36,0.37,0.38,0.39]:
    print(a,minoff(a),flush=True)
