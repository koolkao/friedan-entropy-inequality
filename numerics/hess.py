# Exact Hessian of D along fixed-ratio fibers (K varies): Q(d)=sum c d^2/y - 2 k sum rho d logZ + k^2, k=sum rho d,
# d in V={sum d=0, sum r d=0}. Check Q>=0 (concavity) and the sufficient condition
# S=min_gamma sum (y/c)(rho logZ - g1 - g2 r)^2 <= 1.
import numpy as np, mpmath as mp, sys
mp.mp.dps=120
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def analyze(x,y,a):
    n=len(x); r=[xi/yi for xi,yi in zip(x,y)]; rho=[ri**a for ri in r]
    K=sum(rh*yi for rh,yi in zip(rho,y)); Z=[rh*yi/K for rh,yi in zip(rho,y)]
    c=[a*ri+(1-a)-K*rh for ri,rh in zip(r,rho)]
    b=[rh*mp.log(z) for rh,z in zip(rho,Z)]
    # basis of V
    A=mp.matrix([[1]*n,r])
    # orthonormal-ish null space via numpy on mp->float is risky; do Gram-Schmidt in mp
    E=[]
    for i in range(n):
        v=[mp.mpf(0)]*n; v[i]=mp.mpf(1)
        # project out rows of A and previous E (Euclidean)
        rows=[[mp.mpf(1)]*n, r]+E
        for w in rows:
            nw=sum(t*t for t in w); pr=sum(vi*wi for vi,wi in zip(v,w))/nw
            v=[vi-pr*wi for vi,wi in zip(v,w)]
        # need orthogonality to A rows: rows 0,1 are not orthogonal to each other; redo with orthogonalized rows
        E.append(v) if sum(t*t for t in v)>mp.mpf(10)**(-60) else None
    # orthogonalize A rows first properly
    R0=[mp.mpf(1)]*n; R1=list(r); pr=sum(p*q for p,q in zip(R1,R0))/n; R1=[p-pr for p in R1]
    basis=[]
    for i in range(n):
        v=[mp.mpf(0)]*n; v[i]=mp.mpf(1)
        for w in [R0,R1]+basis:
            nw=sum(t*t for t in w); pr=sum(vi*wi for vi,wi in zip(v,w))/nw; v=[vi-pr*wi for vi,wi in zip(v,w)]
        if sum(t*t for t in v)>mp.mpf(10)**(-40): basis.append(v)
    m=len(basis)
    Wm=[[sum(basis[i][j]*basis[l][j]*c[j]/y[j] for j in range(n)) for l in range(m)] for i in range(m)]
    av=[sum(basis[i][j]*rho[j] for j in range(n)) for i in range(m)]
    bv=[sum(basis[i][j]*b[j] for j in range(n)) for i in range(m)]
    Q=mp.matrix(m,m)
    for i in range(m):
        for l in range(m):
            Q[i,l]=Wm[i][l]+av[i]*av[l]-av[i]*bv[l]-bv[i]*av[l]
    Wmat=mp.matrix(Wm)
    # generalized min eigenvalue of Q relative to W: min d^TQd/d^TWd
    try:
        L=mp.cholesky(Wmat)
    except ValueError:
        return mp.mpf(99),mp.mpf(0),mp.mpf(0)
    Li=L**-1; M=Li*Q*Li.T
    ev=mp.eigsy(M)[0]; lam=min(ev[i] for i in range(m))
    # sufficient: b^T W^-1 b on V
    S=(mp.matrix(bv).T*(Wmat**-1)*mp.matrix(bv))[0]
    return lam,S,K
worst=10; worstS=0
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 300):
    n=int(rng.integers(3,7)); a=mp.mpf(rng.uniform(0.001,0.999))
    x=rng.dirichlet(np.ones(n)*rng.choice([0.05,0.3,1,3])); y=rng.dirichlet(np.ones(n)*rng.choice([0.05,0.3,1,3]))
    x=[mp.mpf(max(v,1e-150)) for v in x]; y=[mp.mpf(max(v,1e-150)) for v in y]
    sx=sum(x); sy=sum(y); x=[v/sx for v in x]; y=[v/sy for v in y]
    lam,S,K=analyze(x,y,a)
    if lam<worst: worst=lam; print("trial",trial,"n",n,"a",mp.nstr(a,4),"K",mp.nstr(K,5),"min gen-eig (Q/W)",mp.nstr(lam,8),"S",mp.nstr(S,6),flush=True)
    worstS=max(worstS,S)
print("min eig",mp.nstr(worst,8),"max S",mp.nstr(worstS,8))
