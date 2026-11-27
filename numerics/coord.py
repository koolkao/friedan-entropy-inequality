# coordinatewise (fedja) reduction: phi(x,y,a)= a x log(1/x)+(1-a) y log(1/y) - Kz log(K/z), K=z+(1-x)^a(1-y)^(1-a)
import numpy as np
from scipy.optimize import minimize
def phi(x,y,a):
    z=x**a*y**(1-a); K=z+(1-x)**a*(1-y)**(1-a)
    return -a*x*np.log(x)-(1-a)*y*np.log(y)-K*z*np.log(K/z)
u=np.linspace(-30,30,1201)  # logit coords
P=1/(1+np.exp(-u))
X,Y=np.meshgrid(P,P)
for a in [0.5,0.4,0.3,0.25,0.2,0.18,0.16,0.15,0.14,0.13,0.12,0.11,0.1,0.09,0.08,0.05]:
    v=phi(X,Y,a); i=np.nanargmin(v)
    x0,y0=X.ravel()[i],Y.ravel()[i]
    # refine
    fun=lambda t: phi(1/(1+np.exp(-t[0])),1/(1+np.exp(-t[1])),a)
    r=minimize(fun,[np.log(x0/(1-x0)),np.log(y0/(1-y0))],method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-18,'maxiter':5000})
    print(a, "grid min",v.ravel()[i],"refined",r.fun,"at",1/(1+np.exp(-r.x)))
