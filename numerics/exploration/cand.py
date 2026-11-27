# Test candidate multipliers mu=c_a(K), nu=c_{1-a}(K), c_b(K)=K^{1/b} log(1/K)/(1-K^{1/b})
import numpy as np, sys
def c(b,K): q=K**(1/b); return q*np.log(1/K)/(1-q)
def xlogx(x): 
    x=np.asarray(x,float); return np.where(x>0, x*np.log(np.where(x>0,x,1)),0.0)
def g(x,y,a,K,mu,nu):
    z=x**a*y**(1-a)
    with np.errstate(all='ignore'):
        zl=np.where(z>0, z*np.log(K/np.where(z>0,z,1)),0.0)
    return -a*xlogx(x)-(1-a)*xlogx(y)-K*zl+mu*(x-z/K)+nu*(y-z/K)
def feas(x,y,a,K):
    z=x**a*y**(1-a); H=(1-x)**a*(1-y)**(1-a)
    return np.minimum(K-z, z+H-K)
def ax(lo,N):
    a=np.exp(np.linspace(lo,np.log(0.5),N)); b=1-np.exp(np.linspace(np.log(0.5),-36,N))
    return np.unique(np.concatenate([a,b]))
def sample(a,K,N=400):
    P=[]
    ys=ax(-40/(1-a),N); xs=ax(-40/a,N)
    # lower boundary z=K param by y and by x
    xl=(K/ys**(1-a))**(1/a); m=xl<=1; P.append(np.stack([xl[m],ys[m]],1))
    yl=(K/xs**a)**(1/(1-a)); m=yl<=1; P.append(np.stack([xs[m],yl[m]],1))
    P.append(np.array([[K**(1/a),1.0],[1.0,K**(1/(1-a))]]))
    # upper boundary + interior: for each x, y in [ , ]
    for x in xs:
        v=feas(x,ys,a,K); ok=v>=0
        P.append(np.stack([np.full(ok.sum(),x),ys[ok]],1))
        for i in np.where(ok[1:]!=ok[:-1])[0]:
            lo,hi=ys[i],ys[i+1]; flo=ok[i]
            for _ in range(80):
                mid=0.5*(lo+hi)
                if (feas(x,mid,a,K)>=0)==flo: lo=mid
                else: hi=mid
            P.append(np.array([[x, lo if flo else hi]]))
    for y in ys:
        v=feas(xs,y,a,K); ok=v>=0
        for i in np.where(ok[1:]!=ok[:-1])[0]:
            lo,hi=xs[i],xs[i+1]; flo=ok[i]
            for _ in range(80):
                mid=0.5*(lo+hi)
                if (feas(mid,y,a,K)>=0)==flo: lo=mid
                else: hi=mid
            P.append(np.array([[lo if flo else hi, y]]))
    P=np.concatenate(P); P=P[feas(P[:,0],P[:,1],a,K)>=-1e-13]
    return P[:,0],P[:,1]
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 200
    worst=(1,None)
    for a in [0.5,0.4,0.3,0.2,0.1,0.05,0.02,0.01]:
        for K in [0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1,0.03,0.01,0.001]:
            x,y=sample(a,K,N); mu,nu=c(a,K),c(1-a,K)
            G=g(x,y,a,K,mu,nu); i=np.argmin(G/(x+y))
            G0=g(x,y,a,K,0,0); j=np.argmin(G0/(x+y))
            r=G[i]/(x[i]+y[i])
            print(f"a={a} K={K} min g/(x+y)={r:.3e} at ({x[i]:.4g},{y[i]:.6g}); mu=nu=0: {G0[j]/(x[j]+y[j]):.3e}",flush=True)
            if r<worst[0]: worst=(r,(a,K,x[i],y[i]))
    print("WORST",worst)
