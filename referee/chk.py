import numpy as np,subprocess
s3=3**.5
def core(c): t=np.arctan(np.sqrt(2*c)); return 6*np.sqrt(2*c)+(1+2*c)*(np.pi-6*t)
# pixel check from the paper's region definitions
c=.02; L=np.array([(2*m+n,s3*n) for m in range(-4,5) for n in range(-3,4)],float); N=2400
g=(np.arange(N)+.5)/N*2.4-1.2; X,Y=np.meshgrid(g,g); A=(2.4/N)**2
hexa=np.ones_like(X,bool)
for l in L:
    if 0<np.hypot(*l)<2.1: hexa&=X*l[0]+Y*l[1]<=2
r=np.hypot(X,Y); cor=hexa&(r*r<=1+2*c); print('core pixel',cor.sum()*A,'formula',core(c),'pi+..',)
for x in ((.3,.1),(1.3,.4),(2.003,.02)):
    W=np.ones_like(X,bool);D=W.copy()
    for l in L:
        q=np.array(x)+l;n2=q@q; W&=2*(X*q[0]+Y*q[1])<n2; D&=2*(X*q[0]+Y*q[1])<=n2*r
    K=(cor&~W&(r>=1)&D).sum()*A;E=(W&hexa&~cor).sum()*A
    th=(np.arange(200000)+.5)*2*np.pi/200000;U=np.stack([np.cos(th),np.sin(th)]);Q=np.array(x)+L;n2=(Q**2).sum(1)[:,None]; d=Q@U
    rho=np.where(d>0,n2/(2*np.where(d>0,d,1)),1e9).min(0);f=(th+np.pi/6)%(np.pi/3)-np.pi/6;h2=1/np.cos(f)**2;T=np.minimum(1+2*c,h2);m=np.minimum(rho**2,h2)
    print(x,'pixel K,E %.5f %.5f'%(K,E),'polar %.5f %.5f'%((np.where(rho>=1,np.maximum(T-m,0),0)/2).mean()*2*np.pi,(np.maximum(m-T,0)/2).mean()*2*np.pi))
P={2:"(0.000,0.000) (1.688,-1.476) (0.281,-0.055) (3.003,-2.627) (-0.246,-1.985) (1.408,-1.421) (1.162,-3.406) (3.530,-0.697) (1.934,0.508) (1.876,-1.261) (1.596,-1.206) (3.284,-2.682) (1.350,-3.190) (2.757,-4.611)",8:"(0.000,0.000) (2.156,-3.357) (2.169,-3.633) (1.999,-0.043) (0.962,-1.753) (3.193,-1.647) (0.170,-3.589) (0.975,-2.029) (-1.024,-1.985) (1.194,-1.604) (-0.792,-1.836) (2.961,-1.797) (0.013,-0.276) (1.207,-1.880)"}
for i,c in ((2,.026),(8,.032)):
    p=np.array([eval(a) for a in P[i].split()]); b=(core(c)-2*s3*13/14)/13*1e4; S=0;R=[(j,k,np.hypot(*(p[j]-p[k]))) for j in range(14) for k in range(14) if j!=k]
    o=subprocess.run(['./m2'],input=''.join('%.8f 600\n'%a[2] for a in R),capture_output=True,text=True).stdout.split('\n'); V=np.array([[float(z) for z in l.split()] for l in o if l]); k=V[:,1+i];e=V[:,11+i]
    M=np.zeros(14); 
    for (j,kk,_),ee in zip(R,e): M[j]=max(M[j],ee)
    print(c,'direct LHS %.0f'%((k-b).sum()-M.sum()),'window pairs',sum(1.98<a[2]<2.025 for a in R)//2)
