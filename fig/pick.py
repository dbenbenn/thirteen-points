import numpy as np
from data import *
c=(1.075**2-1)/2; best=[]
for r in np.arange(.3,1.16,.05):
    for a in np.arange(0,31,3):
        for th0 in (0,):
            x=np.array([r*np.cos(np.radians(a)),r*np.sin(np.radians(a))]); w=x+L; w=w[(w**2).sum(1)<9]; d=w@np.stack([ct,st]); q=(w**2).sum(1)[:,None]
            rho=np.where(d>0,q/(2*np.where(d>0,d,1)),1e9).min(0); m=np.minimum(rho**2,h2); T=np.minimum(1+2*c,h2)
            K=((rho>1)*np.maximum(T-m,0)/2).mean()*2*np.pi; E=np.maximum(m-T,0).mean()/2*2*np.pi; best.append((min(K,2*E),K,E,r,a))
print(sorted(best)[-6:])
