cd /tmp/ref13; gcc -O3 -ffast-math -o m2 m.c -lm; gcc -O3 -ffast-math -o sa2 sa2.c -lm
for k in 0 1 2 3; do ./m2 < in$k > o2$k & done; wait; cat o2? > t2.txt
python3 - <<'P'
import numpy as np
D=np.loadtxt('t2.txt');D=D[np.argsort(D[:,0])];r=D[:,0];K=D[:,1:11];E=D[:,11:];caps=[.022,.024,.026,.027,.028,.029,.030,.031,.032,.034];g=np.arange(24001)/2000;s3=3**.5
def core(c): t=np.arctan(np.sqrt(2*c)); return 6*np.sqrt(2*c)+(1+2*c)*(np.pi-6*t)
print('K near 2, c=.03',[(a,round(v,2)) for a,v in zip(r,K[:,6]) if 1.997<a<2.005])
f=open('jobs2','w')
for i,c in enumerate(caps):
    b=(core(c)-2*s3*13/14)/13*1e4; np.savetxt(f'u{i}',np.stack([np.interp(g,r,K[:,i]),np.interp(g,r,E[:,i])],1),fmt='%.6g')
    j=np.argmin(abs(r-2.000001)); print(c,'b14 %.2f'%b,'K2 %.1f E2 %.1f'%(K[j,i],E[j,i]),'Kmean far %.2f'%K[r>30,i].mean())
    # three clusters 5,5,4 at the corners of a triangle of side 2, cluster distance d->0
    for d in (.005,.05): print('   clusters 5/5/4, d=%g: LHS %.0f'%(d,130*(K[j,i]-b)+52*(np.interp(d,r,K[:,i])-b)-14*np.interp(d,r,E[:,i])))
    for s in (1,2): f.write(f'./sa2 u{i} {b:.5f} 14 70 {s*31+i}\n')
P
xargs -P4 -d'\n' -n1 sh -c < jobs2
