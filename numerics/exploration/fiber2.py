# Is D concave along fibers {fixed s_j=log(x_j/y_j)}, y in polytope {y>=0, sum y=1, sum y e^s=1}? (K varies)
import numpy as np
rng=np.random.default_rng(11)
def eta(t): return np.where(t>0,-t*np.log(np.where(t>0,t,1)),0.0)
def D(x,y,a):
    z=x**a*y**(1-a); K=z.sum(); Z=z/K
    return a*eta(x).sum()+(1-a)*eta(y).sum()-K**2*eta(Z).sum()
worst=0
for trial in range(20000):
    n=rng.integers(3,7); a=rng.uniform(0.01,0.99)
    x=rng.dirichlet(np.ones(n)*rng.choice([0.3,1,3])); y=rng.dirichlet(np.ones(n)*rng.choice([0.3,1,3]))
    s=np.log(x/y)
    # random direction d with sum d=0, sum d e^s=0
    M=np.stack([np.ones(n),np.exp(s)]); d=rng.normal(size=n); d-=M.T@np.linalg.lstsq(M.T,d,rcond=None)[0]
    tmax=min([ -y[i]/d[i] for i in range(n) if d[i]<0]+[np.inf]); tmin=max([ -y[i]/d[i] for i in range(n) if d[i]>0]+[-np.inf])
    h=1e-3*min(tmax,-tmin)
    f=lambda t: D((y+t*d)*np.exp(s),y+t*d,a)
    sec=(f(h)-2*f(0)+f(-h))/h**2
    scale=abs(f(0))+1e-12
    if sec>0 and sec*h**2/scale>1e-9:
        worst=max(worst,sec); 
        if sec>=worst: print("convex direction found",trial,n,round(a,3),"second diff",sec, "D",f(0)); 
print("max positive second derivative",worst)
