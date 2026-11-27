# Sanity check of the reduction: for fixed K and fixed atom directions, D is concave in the
# scalings Z_j on the polytope {Z>=0, sum Z=1, sum Z p=1, sum Z q=1}; check D(vertex) <= D(orig).
import numpy as np, itertools
rng=np.random.default_rng(7)
def eta(t): return np.where(t>0,-t*np.log(np.where(t>0,t,1)),0.0)
def D(x,y,a):
    z=x**a*y**(1-a); K=z.sum(); Z=z/K
    return a*eta(x).sum()+(1-a)*eta(y).sum()-K**2*eta(Z).sum()
viol=0; tests=0
for trial in range(3000):
    n=rng.integers(4,8); a=rng.uniform(0.02,0.98)
    x=rng.dirichlet(np.ones(n)*rng.choice([0.2,1,3])); y=rng.dirichlet(np.ones(n)*rng.choice([0.2,1,3]))
    z=x**a*y**(1-a); K=z.sum(); Z=z/K; p=x/Z; q=y/Z
    d0=D(x,y,a)
    M=np.stack([np.ones(n),p,q])
    best=np.inf
    for S in itertools.combinations(range(n),3):
        if np.linalg.cond(M[:,S])>1e8: continue
        try: Zs=np.linalg.solve(M[:,S],np.ones(3))
        except np.linalg.LinAlgError: continue
        if (Zs<-1e-14).any(): continue
        Zv=np.zeros(n); Zv[list(S)]=np.maximum(Zs,0)
        xv=Zv*p; yv=Zv*q
        Kv=(xv**a*yv**(1-a)).sum()
        assert abs(Kv-K)<1e-9 and abs(xv.sum()-1)<1e-9 and abs(yv.sum()-1)<1e-9
        best=min(best,D(xv,yv,a)); tests+=1
    if best>d0+1e-12: viol+=1
print("configs",3000,"vertex evaluations",tests,"cases where min over vertices > D(orig):",viol)
# inspect violations
