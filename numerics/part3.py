import mpmath as mp
mp.mp.dps=40
sig=lambda t: mp.log(1+mp.e**t); s1=lambda t: mp.e**t/(1+mp.e**t); s2=lambda t: s1(t)*(1-s1(t))
eta=lambda t: sig(t)-t*s1(t); etap=lambda t: -t*s2(t)
Delta=lambda a,b: etap(a)-etap(b)+2*(s1(a)-s1(b))*eta(a)
d=lambda q: -q**2*mp.log(q)+(1-q)**2*mp.log(1-q)
W=lambda t: eta(t)/s2(t)
mn=mp.inf
for i in range(1,400):
    a=mp.mpf(i)/10
    for j in range(0,i+1):
        b=a*j/i; mn=min(mn,Delta(a,b))
print("min Delta on t1>=t2>=0 grid:",mp.nstr(mn,6))
print("min d on [1/2,1):",mp.nstr(min(d(mp.mpf(1)/2+mp.mpf(k)/2000) for k in range(0,1000)),6))
print("W increasing on [0,40]:",all(W(mp.mpf(k+1)/10)>=W(mp.mpf(k)/10) for k in range(400)))
# check ratio identity G(al,-bt)/G(al,bt) = W(U-V)/W(U+V) numerically
def G(x,y,a):
    z1=x**a*y**(1-a); z2=(1-x)**a*(1-y)**(1-a); K=z1+z2; p=z1/K
    return K**2*(-p*mp.log(p)-(1-p)*mp.log(1-p))
import random; random.seed(1); err=0
for _ in range(200):
    a=mp.mpf(random.random()); al=mp.mpf(random.uniform(0,8)); bt=mp.mpf(random.uniform(0,8))
    x=1/(1+mp.e**al); y1=1/(1+mp.e**(-bt)); y2=1/(1+mp.e**bt)
    U=a*al; V=(1-a)*bt
    err=max(err,abs(G(x,y1,a)/G(x,y2,a)-W(U-V)/W(U+V)))
print("ratio identity max err:",mp.nstr(err,5))
