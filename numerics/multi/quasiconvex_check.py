import numpy as np
rng=np.random.default_rng(1)
def g(x):
    S=np.exp(x).sum(); P=np.exp(x)/S; return S**2*(-(P*np.log(P)).sum())
def hess(P):
    lam=-np.log(P); H=(P*lam).sum(); l=H+lam
    M=np.diag(P*(l-1))+np.outer(P,P)+np.outer(P,P*lam)+np.outer(P*lam,P)
    return M, P*l
# check formula by finite differences
x=rng.normal(size=4); x=x-np.log(np.exp(x).sum()); P=np.exp(x)
M,gr=hess(P); e=1e-4; n=4
Hf=np.array([[ (g(x+e*np.eye(n)[i]+e*np.eye(n)[k])-g(x+e*np.eye(n)[i]-e*np.eye(n)[k])-g(x-e*np.eye(n)[i]+e*np.eye(n)[k])+g(x-e*np.eye(n)[i]-e*np.eye(n)[k]))/(4*e*e) for k in range(n)] for i in range(n)])
print("fd err",abs(Hf-M).max())
worst=0;cnt=0;neg2=0
for t in range(200000):
    n=rng.integers(2,8); x=rng.normal(size=n)*rng.uniform(0.1,6); P=np.exp(x-x.max()); P/=P.sum()
    if P.min()<1e-300: continue
    M,gr=hess(P)
    ev=np.linalg.eigvalsh(M)
    if (ev< -1e-12).sum()>1: neg2+=1
    # restrict to grad-orthogonal complement
    u=gr/np.linalg.norm(gr); Q=np.eye(n)-np.outer(u,u)
    w,V=np.linalg.eigh(Q); B=V[:,w>0.5]
    m=np.linalg.eigvalsh(B.T@M@B).min()
    if m<-1e-10: cnt+=1; worst=min(worst,m)
print("index>1 count",neg2,"points where Hess not PSD on grad-perp",cnt,"worst",worst)
