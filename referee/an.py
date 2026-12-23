import numpy as np
D=np.loadtxt('/tmp/ref13/t.txt'); D=D[np.argsort(D[:,0])]; r=D[:,0];K=D[:,1:11];E=D[:,11:21]
caps=[.0154,.0162,.018,.02,.023,.026,.032,.045,.07,.12]; s3=3**.5
def core(c): t=np.arctan(np.sqrt(2*c)); return 6*np.sqrt(2*c)+(1+2*c)*(np.pi-6*t)
def beta(c,n): return (core(c)-2*s3*(n-1)/n)/(n-1)*1e4
np.savez('/tmp/ref13/t.npz',r=r,K=K,E=E,caps=caps)
w1,w2,rs=507/256,1035/512,129/512
for i in (1,3):
    b=beta(caps[i],13); F1=((r>=rs)&(r<=w1))|(r>=w2); win=(r>=w1)&(r<=w2); sm=r<=rs+1e-9
    a=(K[win,i].max()-b); e=E[win,i].min(); o=((r>=.3)&(r<=1.96))|(r>=2.04)
    j=np.where(F1)[0][K[F1,i].argmax()]
    print('c',caps[i],'b13 %.3f'%b,'F1 max/b %.3f at %.4f'%(K[j,i]/b,r[j]),'| spike %.3f b'%(K[win,i].max()/b),'a/b %.3f e/b %.3f (at r=%.4f), 12a/b %.3f, 26a-3e %.2f'%(a/b,e/b,r[win][E[win,i].argmin()],12*a/b,26*a-3*e),'| max outside[1.96,2.04],r>=.3: %.3f'%(K[o,i].max()/b))
    # F3 with e
    Ks=K[sm,i];Es=E[sm,i]; sup=np.maximum.accumulate(Ks[::-1])[::-1]
    print('  F3 margin with e true: min (E(r0)-12(supK-b)-e)/b = %.3f at r0=%.3f; E(r0) min/b %.3f'%(((Es-12*(sup-b)-e)/b).min(),r[sm][(Es-12*(sup-b)).argmin()],Es.min()/b), 'K(0+)/b %.2f E(0+)/b %.2f E(2)/b %.2f'%(K[0,i]/b,E[0,i]/b,np.interp(2,r,E[:,i])/b))
    e2=1.4890e-2*1e4;a2=16.651
    print('  F3 margin with paper e %.3f'%(((Es-12*(sup-b)-e2)/b).min()))
j2=np.argmin(abs(r-2.000001)); print('n=14, r=',r[j2])
for i,c in enumerate(caps):
    b=beta(c,14); far=(r>=.3)&((r<1.97)|(r>2.03)); m=K[far,i].max(); print('c %.4f b14 %.2f K(2) %.1f E(2) %.1f ratio %.3f | max K elsewhere %.1f at r=%.2f'%(c,b,K[j2,i],E[j2,i],28/3*(K[j2,i]-b)/E[j2,i],m,r[far][K[far,i].argmax()]))
