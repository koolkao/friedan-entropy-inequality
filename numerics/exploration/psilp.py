import mpmath as mp, numpy as np, sys
from psi import parts
from scipy.optimize import linprog
mp.mp.dps=40
def data(a,K,S):
    R=[parts(mp.mpf(s),a,K) for s in S]
    F=np.array([float(r[0]*r[3]) for r in R]); A=np.array([float(r[1]*r[3]) for r in R]); B=np.array([float(r[2]*r[3]) for r in R])
    W=np.array([float((r[1]+r[2]+2)*r[3]) for r in R])
    return F,A,B,W
def lp(F,A,B,W,c,tw=False,box=5):
    if tw:
        r=linprog([0,0,-1],A_ub=np.stack([-A,-B,W],1),b_ub=F,bounds=[(-box,box),(-box,box),(None,None)],method='highs')
    else:
        r=linprog(c+[0],A_ub=np.stack([-A,-B,np.zeros_like(A)],1),b_ub=F,bounds=[(-box,box),(-box,box),(0,0)],method='highs')
    return r.x if r.status==0 else None
if __name__=="__main__":
    a=mp.mpf(sys.argv[1])
    S=np.concatenate([np.linspace(-120,120,961),np.linspace(-15,15,601)])
    for K in [0.999,0.99,0.9,0.7,0.5,0.3,0.1,0.03,0.01]:
        Km=mp.mpf(K); sm=float(-mp.log(1/Km)/a); sp=float(mp.log(1/Km)/(1-a))
        d=np.logspace(-14,0.5,120); S2=np.concatenate([S,[sm,sp],sm+d,sm-d,sp+d,sp-d])
        F,A,B,W=data(a,Km,S2)
        best=lp(F,A,B,W,None,tw=True)
        rr={nm:lp(F,A,B,W,c) for nm,c in [('l-',[1,0]),('l+',[-1,0]),('m-',[0,1]),('m+',[0,-1])]}
        f=lambda v,i: 'NA' if v is None else f"{v[i]:.4e}"
        print(f"a={float(a)} K={K} t*={best[2]:.3e} (lam={best[0]:.4e},mu={best[1]:.4e}) lam[{f(rr['l-'],0)},{f(rr['l+'],0)}] mu[{f(rr['m-'],1)},{f(rr['m+'],1)}] fedja_min={np.min(F/W):.3e}",flush=True)
