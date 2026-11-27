import numpy as np
def h(p): 
    p=np.clip(p,1e-300,1-1e-16); return -p*np.log(p)-(1-p)*np.log(1-p)
def G(x,y,a):
    z1=x**a*y**(1-a); z2=(1-x)**a*(1-y)**(1-a); K=z1+z2; return K**2*h(z1/K)
rng=np.random.default_rng(0); bad=0; N=200000
for _ in range(N):
    a=rng.uniform(0,1); x=rng.uniform(0.5,1); y=rng.uniform(0,0.5)  # opposite sides
    if G(x,y,a)>G(x,1-y,a)+1e-13: bad+=1
print("rearrangement claim violations:",bad,"of",N)
# Q'(u)>=0 claim along constant-Z path for same-side n=2? test monotonicity of Q(u)=(aH(x(u))+(1-a)H(y(u)))/K(u)^2
def path(x,y,a,u):
    X=np.array([x,1-x]); Y=np.array([y,1-y]); z=X**a*Y**(1-a); Z=z/z.sum(); v=np.log(X/Y)
    def p(s): w=Z*np.exp(s*v); return w/w.sum()
    xu=p((1-a)*u); yu=p(-a*u); zz=xu**a*yu**(1-a); K=zz.sum()
    H=lambda q: -(q*np.log(q)).sum()
    return (a*H(xu)+(1-a)*H(yu))/K**2
bad=0; worst=0
for _ in range(20000):
    a=rng.uniform(0.01,0.99); x=rng.uniform(0.5,0.9999); y=rng.uniform(0.5,0.9999)
    U=np.linspace(0,1,101); q=np.array([path(x,y,a,u) for u in U]); d=np.diff(q)
    if d.min()<-1e-12: bad+=1; worst=min(worst,d.min())
print("same-side path monotonicity violations:",bad,"worst step",worst)
