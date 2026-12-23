import numpy as np; from data import *
z=np.load('curves.npz'); rs,M=z['rs'],z['M']
for i,c in enumerate((.0162,.02)):
    b={n:beta(c,n) for n in(12,13)}; k=(rs>=.3)&((rs<1.96)|(rs>2.04)); o=(rs>=129/512)&((rs<=507/256)|(rs>=1035/512)); j=np.argmax(np.where(o,M[:,i,0],0))
    print('cap',c,'max outside [1.96,2.04], r>=.3: %.2fe-4 at r=%.3f'%(M[k,i,0].max()*1e4,rs[k][M[k,i,0].argmax()]),'/beta13 %.3f'%(M[k,i,0].max()/b[13]),'| max on the F1 range %.3f beta13 at r=%.3f'%(M[j,i,0]/b[13],rs[j]))
# mean of K over the torus, and of the radial majorant
def torus(c,N=360):
    x=(np.arange(N)+.5)/N*2; y=(np.arange(N)+.5)/N*s3; tot=0; rng=0
    P=np.array([(a,b) for a in x for b in y]); return P
@nb.njit(parallel=True)
def Kpts(P,caps,ct,st,h2,L):
    acc=np.zeros((len(P),len(caps)))
    for i in nb.prange(len(P)):
        rho=np.full(len(ct),1e18)
        for l in range(len(L)):
            wx,wy=P[i,0]+L[l,0],P[i,1]+L[l,1]; q=wx*wx+wy*wy
            if q>=5.4: continue
            for t in range(len(ct)):
                d=wx*ct[t]+wy*st[t]
                if d>0: rho[t]=min(rho[t],q/(2*d))
        for t in range(len(ct)):
            rr=rho[t]
            if rr>1:
                m=min(rr*rr,h2[t])
                for c in range(len(caps)):
                    T=min(1+2*caps[c],h2[t])
                    if m<T: acc[i,c]+=(T-m)/2
    return acc*2*np.pi/len(ct)
caps=np.array([.0162,.02,.031]); K=Kpts(torus(0),caps,ct,st,h2,L).mean(0)
for c,k in zip(caps,K): print('cap',c,'mean of K %.3fe-4'%(k*1e4),'mean of majorant %.3fe-4'%(2*np.pi**2*c*c/(2*s3)*1e4),'beta13 %.2f beta14 %.2f'%(beta(c,13)*1e4,beta(c,14)*1e4))
r=np.array([2.0000001,.05,.1,.15,.2,.25]); W=means(r,3000,np.array([.0162,.02,.031]),ct,st,h2,L)
for a,w in zip(r,W): print('r %.3f'%a,'K/beta13:',[round(w[i,0]/beta(c,13),3) for i,c in enumerate((.0162,.02))],'E/beta13',[round(w[i,1]/beta(c,13),2) for i,c in enumerate((.0162,.02))],'| c=.031, n=14: K/b %.2f E/b %.2f'%(w[2,0]/beta(.031,14),w[2,1]/beta(.031,14)))
