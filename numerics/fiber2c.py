import numpy as np, mpmath as mp
mp.mp.dps=60
rng=np.random.default_rng(12)
def D(x,y,a):
    z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z)
    e=lambda t: -t*mp.log(t) if t>0 else mp.mpf(0)
    return a*sum(e(t) for t in x)+(1-a)*sum(e(t) for t in y)-K**2*sum(e(t/K) for t in z)
want={1148,1226,2693}
for trial in range(3000):
    n=int(rng.integers(3,6)); a=mp.mpf(rng.uniform(0.001,0.999))
    conc=rng.choice([0.05,0.3,1,3])
    x=rng.dirichlet(np.ones(n)*conc); y=rng.dirichlet(np.ones(n)*rng.choice([0.05,0.3,1,3]))
    x=np.maximum(x,1e-200); y=np.maximum(y,1e-200)
    s=np.log(x/y)
    M=np.stack([np.ones(n),np.exp(s)]); d=rng.normal(size=n); d-=M.T@np.linalg.lstsq(M.T,d,rcond=None)[0]
    if trial not in want: continue
    ym=[mp.mpf(v) for v in y]; es=[mp.e**mp.mpf(v) for v in s]; dm=[mp.mpf(v) for v in d]
    A=mp.matrix([[1]*n,es]); G=A*A.T; c=mp.lu_solve(G, A*mp.matrix(dm)); dm=[dm[i]-sum(A[k,i]*c[k] for k in range(2)) for i in range(n)]
    tmax=min([-ym[i]/dm[i] for i in range(n) if dm[i]<0]); tmin=max([-ym[i]/dm[i] for i in range(n) if dm[i]>0])
    f=lambda t: D([ (ym[i]+t*dm[i])*es[i] for i in range(n)],[ym[i]+t*dm[i] for i in range(n)],a)
    print("trial",trial,"n",n,"a",mp.nstr(a,6),"x",[mp.nstr(v,4) for v in x],"y",[mp.nstr(v,4) for v in y])
    print("  constraint check", mp.nstr(sum(dm),5), mp.nstr(sum(dm[i]*es[i] for i in range(n)),5))
    for fr in ['1e-3','1e-5','1e-8']:
        h=mp.mpf(fr)*min(tmax,-tmin)
        print("  h frac",fr,"second diff",mp.nstr((f(h)-2*f(0)+f(-h))/h**2,10))
    # sample along the whole segment
    T=[tmin+(tmax-tmin)*k/40 for k in range(41)]
    vals=[f(t) for t in T]
    print("  D along segment:",[mp.nstr(v,5) for v in vals[::5]])
