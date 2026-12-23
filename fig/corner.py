"""Figure: shortfall and excess in one corner of the hexagon (18 points of Bundo-Nakai, Appendix C; point 6, corner 3)."""
import numpy as np, matplotlib; matplotlib.use('pdf'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,'pdf.fonttype':42}); BL,OR,LO,LB,GR,INK='#257de0','#f47230','#fbd9c6','#d3e5fa','#a0a0a0','#191919'; s3=3**.5
L=np.array([(2*m+n,s3*n) for m in range(-4,5) for n in range(-4,5)],float); RO=(26/25)**.5
AB=np.array([(-709,0),(709,0),(397,-794),(-397,794),(460,-920),(-460,920),(-149,-312),(-461,312),(461,-312),(149,312),(-644,-584),(-1228,584),(1228,-584),(644,584),(-149,-810),(-959,810),(959,-810),(149,810)])/2000
P=np.stack([2*AB[:,0]+AB[:,1],s3*AB[:,1]],1); k,c=6,3; t=c*np.pi/3; M=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
X0,X1,Y0,Y1=-.45,.45,.925,1.165; gx=np.linspace(X0,X1,1500); gy=np.linspace(Y0,Y1,400); G=np.stack(np.meshgrid(gx,gy),-1); R=np.hypot(G[...,0],G[...,1])
def signed(x):                                                    # > 0 where the point at relative position x is farther than ours
    v=(x+L); v=v[(v**2).sum(1)<9]; Z=G@M.T; return np.min([((v_**2).sum()/2-Z@v_)/np.hypot(*v_) for v_ in v],axis=0)
F=[signed(P[j]-P[k]) for j in range(18) if j!=k]; H=np.min([1-np.abs(G@np.array([np.cos(a),np.sin(a)])) for a in (0,np.pi/3,2*np.pi/3)],axis=0); hexin=H>=0
U=np.max(F,axis=0)>0; ex=[((f>0)&hexin&(R>RO)).sum() for f in F]; e=int(np.argmax(ex)); share=hexin&~U; print('share inside the disk',(share&(R<1)).sum(),'biggest excess',e,sorted(ex)[-3:])
f,a=plt.subplots(figsize=(5.9,1.25)); f.subplots_adjust(0,0,1,1)
def fill(m,co): a.contourf(gx,gy,m.astype(float),levels=[.5,1.5],colors=[co])
fill(share,LO); fill(share&(R>=1)&(R<=RO),OR); fill((F[e]>0)&hexin,LB); fill((F[e]>0)&hexin&(R>RO),BL)
for i,q in enumerate(F):
    if (q>0).any(): a.contour(gx,gy,np.where(hexin,q,np.nan),levels=[0],colors=[BL if i==e else GR],linewidths=[1.2 if i==e else .7])
a.contour(gx,gy,H,levels=[0],colors=[INK],linewidths=1.2); th=np.linspace(np.pi/3,2*np.pi/3,300)
for r,s in ((1,'-'),(RO,(0,(1.2,1.6)))): a.plot(r*np.cos(th),r*np.sin(th),color=INK,lw=1.0,ls=s)
def lab(txt,xy,at,ha): a.annotate(txt,xy=xy,xytext=at,ha=ha,va='center',arrowprops=dict(arrowstyle='-',color=INK,lw=.6,shrinkA=2,shrinkB=0))
a.text(-.058,1.068,'our share',ha='center',va='center',fontsize=8.5)
lab('joint shortfall',(-.17,1.0),(-.31,1.115),'right'); lab('excess',(.13,1.05),(.25,1.13),'left')
a.text(.125,.948,"another point's region",ha='center',va='center',fontsize=8,bbox=dict(fc=LB,ec='none',pad=1))
pt=lambda r,g:(r*np.sin(np.radians(g)),r*np.cos(np.radians(g)))
lab('edge of the core',pt(1.0198,20.6),(.42,1.03),'left'); lab('unit circle',pt(1.0,-22.3),(-.45,1.0),'right')
a.set_xlim(X0-.2,X1+.2); a.set_ylim(Y0,Y1+.005); a.set_aspect('equal'); a.axis('off'); f.savefig('fig4.pdf')
