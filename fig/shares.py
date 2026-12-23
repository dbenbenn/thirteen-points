"""Figure: the plane of shifts divided by which point is farthest. The hardest 13-point set found (minimax torus distance 0.98426)."""
import numpy as np, json, matplotlib; matplotlib.use('pdf'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,'pdf.fonttype':42}); BL,OR,GR,INK='#257de0','#f47230','#9a9a9a','#191919'; s3=3**.5
P=np.array(json.load(open('p13.json'))); P=P-P.mean(0); n=len(P); L=np.array([(2*m+n,s3*n) for m in range(-4,5) for n in range(-4,5)],float)
def d(Z,p): return np.sqrt(((Z[...,None,:]-p-L)**2).sum(-1).min(-1))                 # torus distance
def hexmask(Y):
    return np.max([(Y@l)/2-1 for l in L if 0<np.hypot(*l)<2.1],axis=0)
N=900; g=np.linspace(-1.2,1.2,N); Y=np.stack(np.meshgrid(g,g),-1); H=hexmask(Y)
best=None
for k in range(n):
    D=np.stack([d(P[k]+Y[::6,::6],p) for p in P]); w=(D.argmax(0)==k)&(H[::6,::6]<0); best=max(best or (0,0),(w.sum(),k))
k=best[1]; D=np.stack([d(P[k]+Y,p) for p in P]); A=D.argmax(0); W=(A==k)&(H<0); print('point',k,P[k],'share',W.sum()*(g[1]-g[0])**2,'smallest max distance',D.max(0)[H<0].min())
R=np.where(W,np.hypot(Y[...,0],Y[...,1]),0); i=np.unravel_index(R.argmax(),R.shape); 
c=W&(R>1.03); from collections import deque                                               # a point well inside the largest piece of the share
E=np.ones_like(W); depth=np.zeros(W.shape,int); cur=W.copy()
while cur.any(): depth+=cur; cur=cur&np.roll(cur,1,0)&np.roll(cur,-1,0)&np.roll(cur,1,1)&np.roll(cur,-1,1)
i=np.unravel_index(depth.argmax(),depth.shape); y=Y[i]; z=P[k]+y; print('shift',z,'distance',np.hypot(*y),'others',sorted(D[:,i[0],i[1]])[-3:])
good=(D.max(0)<1)&(H<0); print('area of shifts that miss no point %.5f'%(good.sum()*(g[1]-g[0])**2),'of',2*s3)
ar=[((A==m)&(H<0)).sum()*(g[1]-g[0])**2 for m in range(n)]; print('shares',np.round(ar,3)); dz=D[:,i[0],i[1]]
j=max((m for m in range(n) if m!=k and dz[m]<.93),key=lambda m:ar[m]); B=(A==j)&(H<0); print('blue',j,P[j],'distance',dz[j],'share',ar[j])
f,(a,b)=plt.subplots(1,2,figsize=(6.0,2.95),gridspec_kw={'width_ratios':[1.12,1]})
for l in L:
    q=z+l
    if abs(q[0])<2.6 and abs(q[1])<2.4: a.add_patch(plt.Circle(q,1,fc='#ececec',ec=GR,lw=.8)); a.plot(*q,'+',color=INK,ms=6 if np.hypot(*(q-z))<1e-9 else 4,mew=1.2 if np.hypot(*(q-z))<1e-9 else .5)
o=np.arange(n)!=k; a.plot(P[o,0],P[o,1],'o',color=INK,ms=3.2,mew=0); a.plot(*P[k],'o',color=OR,ms=6,mec='w',mew=.8); a.plot(*P[j],'o',color=BL,ms=6,mec='w',mew=.8)
a.set_xlim(-1.75,1.75); a.set_ylim(-1.6,1.6); a.set_aspect('equal'); a.axis('off'); a.set_title('one shift of the packing',fontsize=9)
b.contourf(g,g,W.astype(float),levels=[.5,1.5],colors=[OR]); b.contourf(g,g,B.astype(float),levels=[.5,1.5],colors=[BL]); T=np.where(H<0,A,-1)
e=np.zeros((N,N),bool); e[:-1]|=T[:-1]!=T[1:]; e[:,:-1]|=T[:,:-1]!=T[:,1:]; e&=H<-.004
for m in range(n):
    if (T==m).any(): b.contour(g,g,np.where(H<0,(A==m)*1.,np.nan),levels=[.5],colors=[GR],linewidths=.45)
V=np.array([(2/s3*np.sin(t),2/s3*np.cos(t)) for t in np.arange(7)*np.pi/3]); b.plot(V[:,0],V[:,1],color=INK,lw=1.1); t=np.linspace(0,2*np.pi,361); b.plot(np.cos(t),np.sin(t),color=INK,lw=.9)
b.plot(0,0,'o',color=OR,ms=5.5,mec='w',mew=.8); b.plot(*y,'+',color=INK,ms=7,mew=1.4); b.set_aspect('equal'); b.set_xlim(-1.2,1.2); b.set_ylim(-1.2,1.2); b.axis('off'); b.set_title('the plane of shifts',fontsize=9)
f.subplots_adjust(left=.01,right=.99,bottom=.01,top=.91,wspace=.06); f.savefig('fig0.pdf')
