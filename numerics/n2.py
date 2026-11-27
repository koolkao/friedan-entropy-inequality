# n=2 case: D(x,y,a) = a h(x)+(1-a)h(y) - K^2 H(Z); scan D/(a(1-a)(x-y)^2)
import numpy as np
def h(p): 
    p=np.clip(p,1e-300,1); q=np.clip(1-p,1e-300,1); return -p*np.log(p)-q*np.log(q)
def D(x,y,a):
    z1=x**a*y**(1-a); z2=(1-x)**a*(1-y)**(1-a); K=z1+z2
    return a*h(x)+(1-a)*h(y)-K**2*h(z1/K)
s=np.concatenate([np.logspace(-12,-1,150),np.linspace(0.1,0.9,200),1-np.logspace(-1,-12,150)])
X,Y=np.meshgrid(s,s)
for a in [0.5,0.3,0.1,0.03,0.01,0.001]:
    d=D(X,Y,a); r=d/(a*(1-a)*(X-Y)**2+1e-300); m=X!=Y
    i=np.argmin(np.where(m,r,np.inf))
    print(a,"min D",d[m].min(),"min ratio",r.ravel()[i],"at",X.ravel()[i],Y.ravel()[i])
