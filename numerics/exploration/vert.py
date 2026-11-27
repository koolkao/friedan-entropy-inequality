import numpy as np
from scipy.optimize import linprog
from cand import sample, g, c
for a in [0.5,0.3,0.1]:
  for K in [0.9,0.5,0.2]:
    x,y=sample(a,K,120); z=x**a*y**(1-a)
    F=g(x,y,a,K,0,0); A=x-z/K; B=y-z/K
    m=np.isfinite(F); x,y,z,F,A,B=x[m],y[m],z[m],F[m],A[m],B[m]
    r=linprog([1,1],A_ub=np.stack([-A,-B],1),b_ub=F,bounds=[(-5,5),(-5,5)],method='highs')
    mu,nu=r.x; G=F+mu*A+nu*B
    idx=np.argsort(G/(x+y))[:4]
    print(a,K,"vertex",round(mu,5),round(nu,5),[(round(x[i],5),round(y[i],5),'%.1e'%G[i], 'lowbd' if abs(z[i]-K)<1e-9 else 'upbd' if abs(z[i]+(1-x[i])**a*(1-y[i])**(1-a)-K)<1e-9 else 'int') for i in idx])
