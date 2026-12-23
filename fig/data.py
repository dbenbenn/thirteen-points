"""float values for the paper: mean shortfall A_c(r), mean excess E_c(r) by areas in polar form, for several caps.  numba"""
import numpy as np, numba as nb, sys, json
s3=3**.5; NT=2880; th=(np.arange(NT)+.5)*2*np.pi/NT; ph=np.abs((th+np.pi/6)%(np.pi/3)-np.pi/6); h2=1/np.cos(ph)**2; ct,st=np.cos(th),np.sin(th)
L=np.array([(2*m+n,s3*n) for m in range(-5,6) for n in range(-5,6)],float)
@nb.njit(parallel=True,fastmath=True)
def means(rs,na,caps,ct,st,h2,L):
    out=np.zeros((len(rs),len(caps),2)); s3=3**.5
    for i in nb.prange(len(rs)):
        r=rs[i]; n=max(int(na*r),240); n=min(n,4000); acc=np.zeros((len(caps),2)); rho=np.empty(len(ct))
        for a in range(n):
            al=(a+.5)*np.pi/3/n; x,y=r*np.cos(al),r*np.sin(al); j=round(y/s3); x-=j; y-=s3*j; x-=2*round(x/2); rho[:]=1e18
            for l in range(len(L)):
                wx,wy=x+L[l,0],y+L[l,1]; q=wx*wx+wy*wy
                if q>=5.4: continue
                for t in range(len(ct)):
                    d=wx*ct[t]+wy*st[t]
                    if d>0:
                        v=q/(2*d)
                        if v<rho[t]: rho[t]=v
            for t in range(len(ct)):
                rr=rho[t]; m=min(rr*rr,h2[t])
                for c in range(len(caps)):
                    T=min(1+2*caps[c],h2[t])
                    if rr>1 and m<T: acc[c,0]+=(T-max(m,1.))/2
                    if m>T: acc[c,1]+=(m-T)/2
        out[i]=acc*2*np.pi/len(ct)/n
    return out
def core(c): t=np.arctan(np.sqrt(2*c)); return np.pi+6*(np.sqrt(2*c)-t)+12*c*(np.pi/6-t)      # |Core|
def beta(c,n): return (core(c)-2*s3*(n-1)/n)/(n-1)
if __name__=='__main__':
    rs=np.unique(np.concatenate([np.linspace(.01,.3,30),np.linspace(.3,1.95,120),np.linspace(1.95,2.06,111),np.linspace(2.06,12,700)])); caps=np.array([.0162,.02])
    M=means(rs,900,caps,ct,st,h2,L); np.savez('curves.npz',rs=rs,caps=caps,M=M)
    for c in caps: print('cap',c,'core',core(c),'beta',{n:round(beta(c,n)*1e4,3) for n in (11,12,13,14)},'mean of K',None)

