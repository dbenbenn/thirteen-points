cd /tmp/ref13; gcc -O3 -ffast-math -o sa sa.c -lm
python3 - <<'P'
import numpy as np
z=np.load('t.npz');r,K,E,caps=z['r'],z['K'],z['E'],z['caps'];g=np.arange(24001)/2000
s3=3**.5
def core(c): t=np.arctan(np.sqrt(2*c)); return 6*np.sqrt(2*c)+(1+2*c)*(np.pi-6*t)
f=open('jobs','w')
for i,c in enumerate(caps):
    np.savetxt(f'tab{i}',np.stack([np.interp(g,r,K[:,i]),np.interp(g,r,E[:,i])],1),fmt='%.6g')
    for n in (13,14,15,16):
        b=(core(c)-2*s3*(n-1)/n)/(n-1)*1e4
        if c<.05 and (n==14 or (c in(.02,.026,.032) and n>14) or (n==13 and c==.02)): f.write(f'./sa tab{i} {b:.5f} {n} 60 {i}\n')
for i in (1,3,5): 
    k=[(round(a,3)) for a in r if a<.4 and np.interp(a,r,K[:,i])>(core(caps[i])-2*s3*12/13)/12*1e4]; print(caps[i],'K>b13 for small r in',k[0] if k else None,k[-1] if k else None)
    m=(r<12); print(' min E',E[m,i].min(),'at',r[m][E[m,i].argmin()],' E at .3,.5,1:',np.interp([.3,.5,1,1.5],r,E[:,i]))
P
xargs -P4 -d'\n' -n1 sh -c < jobs
