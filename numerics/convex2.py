import numpy as np, mpmath as mp
mp.mp.dps=50
rng=np.random.default_rng(1)
def R(x,y,a):
    z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z)
    return K**2*(-sum((zi/K)*mp.log(zi/K) for zi in z if zi>0))
def d2min(x,y,N=200):
    A=[mp.mpf(i)/N for i in range(N+1)]
    r=[R(x,y,a) for a in A]
    d=[(r[i+1]-2*r[i]+r[i-1])*N*N for i in range(1,N)]
    i=min(range(len(d)),key=lambda k:d[k]); return d[i],A[i+1]
worst=0
for trial in range(1700):
    n=rng.integers(2,7)
    x=rng.dirichlet(np.ones(n)*rng.choice([0.1,0.5,1,3])); y=rng.dirichlet(np.ones(n)*rng.choice([0.1,0.5,1,3]))
    if trial in (1679,983,584,400,245):
        xm=[mp.mpf(float(v)) for v in x]; ym=[mp.mpf(float(v)) for v in y]
        s=sum(xm); xm=[v/s for v in xm]; s=sum(ym); ym=[v/s for v in ym]
        print(trial, [mp.nstr(v,5) for v in xm],[mp.nstr(v,5) for v in ym], [mp.nstr(t,8) for t in d2min(xm,ym)])
