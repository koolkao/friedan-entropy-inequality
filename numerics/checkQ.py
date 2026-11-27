# (1) verify -D'' along fiber equals Q(t) (t=d/y); (2) verify Q >= (m^2 K/(1-K))(1+2K(1-K)H - K^2 V); (3) max varentropy on Delta_3
import mpmath as mp, numpy as np
mp.mp.dps=50
rng=np.random.default_rng(3)
def D(x,y,a):
    z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z)
    e=lambda t: -t*mp.log(t)
    return a*sum(e(t) for t in x)+(1-a)*sum(e(t) for t in y)-K**2*sum(e(t/K) for t in z)
maxerr=0; minslack=mp.inf
for trial in range(200):
    n=3; a=mp.mpf(rng.uniform(0.01,0.99))
    x=[mp.mpf(v) for v in rng.dirichlet(np.ones(n))]; y=[mp.mpf(v) for v in rng.dirichlet(np.ones(n))]
    sx=sum(x); x=[v/sx for v in x]; sy=sum(y); y=[v/sy for v in y]
    t=[x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]
    r=[xi/yi for xi,yi in zip(x,y)]; d=[ti*yi for ti,yi in zip(t,y)]
    f=lambda h: D([ (y[i]+h*d[i])*r[i] for i in range(n)],[y[i]+h*d[i] for i in range(n)],a)
    h=mp.mpf('1e-12'); fd=-(f(h)-2*f(0)+f(-h))/h**2
    z=[xi**a*yi**(1-a) for xi,yi in zip(x,y)]; K=sum(z); Z=[v/K for v in z]
    EX=sum(xi*ti**2 for xi,ti in zip(x,t)); EY=sum(yi*ti**2 for yi,ti in zip(y,t)); EZ=sum(Zi*ti**2 for Zi,ti in zip(Z,t))
    m=sum(Zi*ti for Zi,ti in zip(Z,t)); L=sum(Zi*ti*mp.log(Zi) for Zi,ti in zip(Z,t))
    Q=a*EX+(1-a)*EY-K**2*EZ+K**2*m**2-2*K**2*m*L
    maxerr=max(maxerr,abs(fd-Q)/abs(Q))
    H=-sum(Zi*mp.log(Zi) for Zi in Z); V=sum(Zi*mp.log(Zi)**2 for Zi in Z)-H**2
    bound=m**2*K/(1-K)*(1+2*K*(1-K)*H-K**2*V)
    minslack=min(minslack,(Q-bound)/abs(Q))
print("max rel err FD vs formula",mp.nstr(maxerr,5),"; min (Q-bound)/|Q|",mp.nstr(minslack,5))
# max varentropy on Delta_3
from scipy.optimize import minimize
def negV(v):
    p=np.exp(v)/np.exp(v).sum(); H=-(p*np.log(p)).sum(); return -((p*np.log(p)**2).sum()-H**2)
best=0
for _ in range(300):
    r=minimize(negV,rng.normal(0,3,3),method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-15})
    if -r.fun>best: best=-r.fun; bp=np.exp(r.x)/np.exp(r.x).sum()
print("max varentropy on Delta_3 ~",best,"at",np.sort(bp))
for n in [2,4,5,10]:
    best=0
    for _ in range(100):
        r=minimize(negV,rng.normal(0,3,n),method='Nelder-Mead',options={'xatol':1e-12,'fatol':1e-15,'maxiter':20000})
        best=max(best,-r.fun)
    print("n",n,"max V ~",best)
