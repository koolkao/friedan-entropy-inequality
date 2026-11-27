# test convexity in alpha of R(a)=K(a)^2 H(Z_a) for fixed X,Y
import numpy as np
rng=np.random.default_rng(1)
def R(x,y,a):
    z=x**a*y**(1-a); K=z.sum(); Z=z/K
    return K**2*(-(Z*np.log(Z)).sum())
A=np.linspace(0,1,401)
worst=0
for trial in range(20000):
    n=rng.integers(2,7)
    x=rng.dirichlet(np.ones(n)*rng.choice([0.1,0.5,1,3])); y=rng.dirichlet(np.ones(n)*rng.choice([0.1,0.5,1,3]))
    x=np.maximum(x,1e-300); y=np.maximum(y,1e-300)
    r=np.array([R(x,y,a) for a in A])
    d2=r[2:]-2*r[1:-1]+r[:-2]
    m=d2.min()/max(r.max(),1e-12)
    if m<worst: worst=m; print(trial,n,m,"at a=",A[1+np.argmin(d2)],x.round(4),y.round(4),flush=True)
print("worst",worst)
