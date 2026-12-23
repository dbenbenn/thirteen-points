import numpy as np, matplotlib; matplotlib.use('pdf'); import matplotlib.pyplot as plt
from data import beta, s3
plt.rcParams.update({'font.family':'serif','mathtext.fontset':'cm','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#999999','xtick.color':'#666666','ytick.color':'#666666','axes.labelcolor':'#191919','text.color':'#191919','axes.linewidth':.6,'pdf.fonttype':42})
BL,OR,GR='#257de0','#f47230','#666666'; z=np.load('curves.npz'); rs,M=z['rs'],z['M']*1e4
# Figure 1: Perrault's price, truth against bounds
P=[(0,.09,66.2627),(.09,.11,64.2844),(.11,.13,55.3281),(.13,.16,49.2902),(.16,.20,43.0459),(.20,.25,37.4906),(.25,.30,32.8235),(.30,.50,29.7459),(.50,1.43,24.1389),(1.43,1.96,29.8068),(1.96,2.002,42.6601),(2.002,2.005,42.0980),(2.005,2.010,40.3679),(2.010,2.040,40.0956),(2.04,3.25,20.6023),(3.25,3.96,23.4188),(3.96,4,24.2019),(4,4.5,33.4607),(4.5,5.5,33.2697),(5.5,8,32.9641),(8,12,33.0464)]
f,a=plt.subplots(figsize=(5.6,2.9)); x=[];y=[]
for u,v,b in P: x+=[u,v]; y+=[b,b]
a.plot(x,y,color=GR,lw=1.6); k=rs>0; a.plot(rs[k],M[k,0,0],color=OR,lw=1.6)
for n in (12,13): b=beta(.0162,n)*1e4; a.axhline(b,color=GR,lw=.8,ls=(0,(4,3))); a.text(12.08,b,r'$\beta_{%d}$'%n,va='center',color='#191919')
a.text(6.1,36.0,"Perrault's certified bound",color='#191919'); a.text(7.7,14.9,r'true mean shortfall $\overline{K}(r)$',color='#191919')
a.set_xlim(0,12); a.set_ylim(0,70); a.set_xlabel(r'distance $r$ between two points'); a.set_ylabel(r'area $\times 10^{4}$'); f.tight_layout(pad=.3); f.savefig('fig1.pdf'); plt.close()
# Figure 2: price 1/50 in units of beta13
b=beta(.02,13)*1e4; f,(a,c)=plt.subplots(1,2,figsize=(5.9,2.6),gridspec_kw={'width_ratios':[1.35,1]})
for ax in (a,c): ax.axhspan(0,1,color='#f1f1f1',lw=0); ax.plot(rs,M[:,1,0]/b,color=OR,lw=1.6)
a.plot(rs,M[:,1,1]/b,color=BL,lw=1.6); a.set_xlim(0,6); a.set_ylim(0,8); a.set_xlabel(r'distance $r$ between two points'); a.text(2.3,5.2,r'$\overline{E}(r)$'); a.text(4.9,.08+1.05,r'$\overline{K}(r)$'); a.set_ylabel(r'multiples of $\beta$'); a.set_title('all distances',fontsize=9)
c.set_xlim(1.95,2.06); c.set_ylim(0,1.6); c.set_xticks([1.96,2,2.04]); c.set_xlabel(r'distance $r$'); c.set_title(r'$\overline{K}$ near $r=2$',fontsize=9)
for w in (507/256,1035/512): c.axvline(w,color=GR,lw=.7,ls=(0,(4,3)))
c.text(1.9525,1.04,r'$\beta$'); f.tight_layout(pad=.3,w_pad=1.2); f.savefig('fig2.pdf'); plt.close()
# Figure 3: the regions (cap exaggerated)
N=1500; g=np.linspace(-1.32,1.32,N); X,Y=np.meshgrid(g,g); L=np.array([(2*m+n,s3*n) for m in range(-3,4) for n in range(-3,4)]); R=1.075
hexa=np.full_like(X,-9.)
for l in L:
    if 0<np.hypot(*l)<2.1: hexa=np.maximum(hexa,(X*l[0]+Y*l[1])/np.hypot(*l)-1)
v=np.array([1.15*np.cos(np.radians(27)),1.15*np.sin(np.radians(27))]); W=np.full_like(X,-9.); D=np.full_like(X,-9.); r=np.hypot(X,Y)
for l in L:
    q=v+l; n=np.hypot(*q)
    if n<3.2: W=np.maximum(W,(X*q[0]+Y*q[1])/n-n/2); D=np.maximum(D,(X*q[0]+Y*q[1])/np.maximum(r,1e-9)/n-n/2)
core=(hexa<=0)&(r<=R); K=core&(r>=1)&(D<=0)&(W>=0); E=(hexa<=0)&(r>R)&(W<0); f,a=plt.subplots(figsize=(3.3,3.3))
from matplotlib.colors import ListedColormap
for m,co in (((hexa<=0)&(W>=0),'#fbd9c6'),((hexa<=0)&(W<0),'#d3e5fa'),(K,OR),(E,BL)): a.contourf(X,Y,m.astype(float),levels=[.5,1.5],colors=[co])
a.contour(X,Y,hexa,levels=[0],colors=['#191919'],linewidths=1.1); a.contour(X,Y,W,levels=[0],colors=[GR],linewidths=1.0,linestyles=['--'])
t=np.linspace(0,2*np.pi,721); a.plot(np.cos(t),np.sin(t),color='#191919',lw=.7); a.plot(R*np.cos(t),R*np.sin(t),color='#191919',lw=.7,ls=':')
a.plot(0,0,'.',color='#191919',ms=5); a.text(-.1,-.1,'$0$'); C=[v+l for l in L if np.hypot(*(v+l))<1.3]; print('copies of x shown',C,'next distances',sorted(np.hypot(*(v+l)) for l in L)[:5]); [a.plot(*q,'.',color='#191919',ms=5) for q in C]; a.text(v[0]+.04,v[1]-.1,'$x$')
print('K cells',K.sum(),'E cells',E.sum())
a.set_aspect('equal'); a.set_xlim(-1.2,1.25); a.set_ylim(-1.26,1.19); a.axis('off'); f.tight_layout(pad=.1); f.savefig('fig3.pdf')
