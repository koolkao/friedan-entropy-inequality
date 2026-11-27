import numpy as np, sys
from cand import sample, g, c
th=[float(s) for s in sys.argv[1].split(',')]
N=int(sys.argv[2]) if len(sys.argv)>2 else 120
for t in th:
  worst=(9,None); bad=0
  for a in [0.5,0.45,0.4,0.3,0.2,0.1,0.05,0.02,0.01]:
    for K in [0.9999,0.999,0.99,0.95,0.9,0.8,0.7,0.6,0.5,0.4,0.3,0.2,0.1,0.03,0.01]:
        x,y=sample(a,K,N)
        G=g(x,y,a,K,t*c(a,K),t*c(1-a,K))/(x+y); i=np.nanargmin(G)
        if G[i]<-1e-12: bad+=1
        if G[i]<worst[0]: worst=(G[i],(a,K,x[i],y[i]))
  print("theta",t,"bad",bad,"worst",worst,flush=True)
