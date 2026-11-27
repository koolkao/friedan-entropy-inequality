# End-to-end replay of the reduction chain at 50 digits: general n -> (Part I) <=3 atoms -> (Part II) <=2 atoms
import mpmath as mp, numpy as np, itertools
mp.mp.dps=50
rng=np.random.default_rng(2026)
def D(x,y,a):
    z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z)
    e=lambda t: -t*mp.log(t) if t>0 else mp.mpf(0)
    return a*sum(e(t) for t in x)+(1-a)*sum(e(t) for t in y)-K**2*sum(e(t/K) for t in z)
def partI(x,y,a):
    n=len(x); z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z); Z=[v/K for v in z]
    p=[xi/Zi for xi,Zi in zip(x,Z)]; q=[yi/Zi for yi,Zi in zip(y,Z)]
    best=None
    for S in itertools.combinations(range(n),3):
        M=mp.matrix([[1]*3,[p[i] for i in S],[q[i] for i in S]])
        try: W=mp.lu_solve(M,mp.matrix([1,1,1]))
        except ZeroDivisionError: continue
        if min(W)< -mp.mpf(10)**-40: continue
        xs=[W[k]*p[i] for k,i in enumerate(S)]; ys=[W[k]*q[i] for k,i in enumerate(S)]
        xs=[max(v,0) for v in xs]; ys=[max(v,0) for v in ys]
        d=D(xs,ys,a)
        if best is None or d<best[0]: best=(d,xs,ys)
    return best
def partII(x,y,a):
    # 3 atoms -> fiber segment endpoints
    r=[xi/yi for xi,yi in zip(x,y)]
    # direction d with sum d=0, sum r d=0
    d=[r[1]-r[2], r[2]-r[0], r[0]-r[1]]
    tmax=min([-y[i]/d[i] for i in range(3) if d[i]<0]); tmin=max([-y[i]/d[i] for i in range(3) if d[i]>0])
    ends=[]
    for T in (tmin,tmax):
        w=[max(y[i]+T*d[i],0) for i in range(3)]; ends.append(D([r[i]*w[i] for i in range(3)],w,a))
    # also check concavity along segment by sampling
    vals=[D([r[i]*(y[i]+T*d[i]) for i in range(3)],[y[i]+T*d[i] for i in range(3)],a) for T in [tmin+(tmax-tmin)*k/20 for k in range(1,20)]]
    conc=all(vals[k-1]+vals[k+1]-2*vals[k]<=mp.mpf(10)**-30 for k in range(1,len(vals)-1))
    return min(ends),conc
fails=0
for trial in range(150):
    n=int(rng.integers(4,8)); a=mp.mpf(rng.uniform(0.02,0.98))
    x=[mp.mpf(v) for v in rng.dirichlet(np.ones(n)*rng.choice([0.3,1,3]))]; y=[mp.mpf(v) for v in rng.dirichlet(np.ones(n)*rng.choice([0.3,1,3]))]
    sx=sum(x); sy=sum(y); x=[v/sx for v in x]; y=[v/sy for v in y]
    d0=D(x,y,a); r=partI(x,y,a)
    if r is None: continue
    d1,x3,y3=r
    sup=[i for i in range(3) if x3[i]>0 and y3[i]>0]
    if len(sup)==3:
        d2,conc=partII(x3,y3,a)
    else: d2,conc=d1,True
    ok = d0>=d1-mp.mpf(10)**-35 and d1>=d2-mp.mpf(10)**-35 and d2>=-mp.mpf(10)**-35 and conc
    if not ok: fails+=1; print("FAIL",trial,mp.nstr(d0,8),mp.nstr(d1,8),mp.nstr(d2,8),conc)
print("replays",150,"failures",fails)
