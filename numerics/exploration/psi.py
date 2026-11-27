# 1-D reduction: coordinate j <-> s=log(x/y); p=X/Z=K e^{(1-a)s}, q=Y/Z=K e^{-a s};
# Z*(s)=max Z in [0,1/max(1,p,q)] with K(1-Z) <= (1-pZ)^a (1-qZ)^(1-a)
# Psi(s) = log(1/Z*) [a p+(1-a) q-K^2] - [a p log p+(1-a) q log q] + lam (p-1) + mu (q-1)  (this is g/Z)
import mpmath as mp, numpy as np
mp.mp.dps=40
def Zstar(s,a,K):
    p=K*mp.e**((1-a)*s); q=K*mp.e**(-a*s)
    top=1/max(1,p,q)
    h=lambda Z: (1-p*Z)**a*(1-q*Z)**(1-a)-K*(1-Z)
    if h(top)>=0: return top,p,q
    lo,hi=mp.mpf(0),top
    for _ in range(200):
        m=(lo+hi)/2
        if h(m)>=0: lo=m
        else: hi=m
    return lo,p,q
def parts(s,a,K):
    Z,p,q=Zstar(s,a,K)
    base=mp.log(1/Z)*(a*p+(1-a)*q-K**2)-(a*p*mp.log(p)+(1-a)*q*mp.log(q))
    return base,p-1,q-1,Z
if __name__=="__main__":
    import sys
    from scipy.optimize import linprog
    a=mp.mpf(sys.argv[1]); 
    for K in [0.99,0.9,0.7,0.5,0.3,0.1,0.01]:
        K=mp.mpf(K)
        S=np.concatenate([np.linspace(-80,80,1601)])
        rows=[parts(mp.mpf(s),a,K) for s in S]
        F=np.array([float(r[0]) for r in rows]); A=np.array([float(r[1]) for r in rows]); B=np.array([float(r[2]) for r in rows]); W=np.array([float(r[3]) for r in rows])
        # weight: g = Z*Psi ; maximize t with Psi >= t*(p+q)?? use g/(x+y)= Psi/(p+q)
        w=A+B+2
        res={}
        for nm,c in [('lam_min',[1,0,0]),('lam_max',[-1,0,0]),('mu_min',[0,1,0]),('mu_max',[0,-1,0])]:
            r=linprog(c,A_ub=np.stack([-A,-B,np.zeros_like(A)],1),b_ub=F,bounds=[(-5,5),(-5,5),(0,0)],method='highs')
            res[nm]=r.x[:2] if r.status==0 else None
        r=linprog([0,0,-1],A_ub=np.stack([-A,-B,w],1),b_ub=F,bounds=[(-5,5),(-5,5),(None,None)],method='highs')
        print(f"a={float(a)} K={float(K)} best t={r.x[2]:.3e} at lam={r.x[0]:.4e} mu={r.x[1]:.4e} | ranges lam[{res['lam_min'][0]:.4e},{res['lam_max'][0]:.4e}] mu[{res['mu_min'][1]:.4e},{res['mu_max'][1]:.4e}]",flush=True)
