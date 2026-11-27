import numpy as np, mpmath as mp
rng=np.random.default_rng(12)
mp.mp.dps=30
def D(x,y,a):
    z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z)
    e=lambda t: -t*mp.log(t) if t>0 else mp.mpf(0)
    return a*sum(e(t) for t in x)+(1-a)*sum(e(t) for t in y)-K**2*sum(e(t/K) for t in z)
mx=-1e9; vals=[]
for trial in range(3000):
    n=int(rng.integers(3,6)); a=mp.mpf(rng.uniform(0.001,0.999))
    conc=rng.choice([0.05,0.3,1,3])
    x=rng.dirichlet(np.ones(n)*conc); y=rng.dirichlet(np.ones(n)*rng.choice([0.05,0.3,1,3]))
    x=np.maximum(x,1e-200); y=np.maximum(y,1e-200)
    s=np.log(x/y)
    M=np.stack([np.ones(n),np.exp(s)]); d=rng.normal(size=n); d-=M.T@np.linalg.lstsq(M.T,d,rcond=None)[0]
    ym=[mp.mpf(v) for v in y]; es=[mp.e**mp.mpf(v) for v in s]; dm=[mp.mpf(v) for v in d]
    # re-project d exactly in mp
    A=mp.matrix([[1]*n,es]); 
    G=A*A.T
    try: c=mp.lu_solve(G, A*mp.matrix(dm))
    except ZeroDivisionError: continue
    dm=[dm[i]-sum(A[k,i]*c[k] for k in range(2)) for i in range(n)]
    tmax=min([-ym[i]/dm[i] for i in range(n) if dm[i]<0]); tmin=max([-ym[i]/dm[i] for i in range(n) if dm[i]>0])
    h=mp.mpf('1e-6')*min(tmax,-tmin)
    f=lambda t: D([ (ym[i]+t*dm[i])*es[i] for i in range(n)],[ym[i]+t*dm[i] for i in range(n)],a)
    sec=(f(h)-2*f(0)+f(-h))/h**2
    # normalize by |d|^2 relative to y
    nrm=sum(dm[i]**2/ym[i] for i in range(n))
    r=float(sec/nrm); vals.append(r)
    if r>mx: mx=r; print(trial,n,float(a),"sec/norm",r,flush=True)
vals=np.array(vals); print("max",vals.max(),"quantiles",np.quantile(vals,[0,0.01,0.5,0.99,1]))
