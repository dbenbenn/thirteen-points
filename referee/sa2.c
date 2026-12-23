#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define G 24000
static double Kt[G+2],Et[G+2]; static double b; int n;
static unsigned long long s; static double U(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*0x1p-53;}
static inline void val(double r,double*k,double*e){double u=r*2000;int i=(int)u; if(i>=G){*k=Kt[G];*e=Et[G];return;}double f=u-i; if(i==4000||i==3999){*k=Kt[4000]>Kt[i]?Kt[4000]:Kt[i];}else *k=Kt[i]*(1-f)+Kt[i+1]*f; *e=Et[i]*(1-f)+Et[i+1]*f;}
static double F(double*x,double*y){double S=0;static double m[32];for(int i=0;i<n;i++)m[i]=0;for(int i=0;i<n;i++)for(int j=0;j<i;j++){double k,e;val(hypot(x[i]-x[j],y[i]-y[j]),&k,&e);S+=2*(k-b);if(e>m[i])m[i]=e;if(e>m[j])m[j]=e;}for(int i=0;i<n;i++)S-=m[i];return S;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");b=atof(v[2]);n=atoi(v[3]);int runs=atoi(v[4]);s=88172645463325252ull+atoi(v[5])*7919ull;for(int i=0;i<=G;i++)if(fscanf(f,"%lf %lf",Kt+i,Et+i)!=2)return 1;
 double best=-1e18,bx[32],by[32];
 for(int R=0;R<runs;R++){double x[32],y[32];int mode=R%7;double w=mode==0?1:mode==1?2:mode==2?4:8;
  for(int i=0;i<n;i++){x[i]=w*U();y[i]=w*U(); if(mode==4){int t=i%3;double sp=.05+.5*U();x[i]=(t==1?2:t==2?1:0)+sp*(U()-.5);y[i]=(t==2?1.732:0)+sp*(U()-.5);}}
  if(mode>=5){double sp=mode==5?.01+.3*U():.05+.4*U(),q=2*M_PI*U();for(int i=0;i<n;i++){int p=i/2,A=p%3,B=p/3;x[i]=2*A+B+sp*cos(q)*(i%2)+.01*U();y[i]=1.7320508*B+sp*sin(q)*(i%2)+.01*U();}}double cur=F(x,y),T0=100,T;int N=600000;for(int it=0;it<N;it++){T=T0*pow(1e-3,(double)it/N);int i=(int)(U()*n);double ox=x[i],oy=y[i],h=pow(10,-3.3*U())*1.0;
    if(mode<6&&U()<.1){int j=(int)(U()*n);if(j==i)continue;double a=2*M_PI*U(),d=U()<.5?2.0005:.05+.5*U();x[i]=x[j]+d*cos(a);y[i]=y[j]+d*sin(a);}else{x[i]+=h*(U()-.5);y[i]+=h*(U()-.5);}
    double nw=F(x,y);if(nw>=cur||U()<exp((nw-cur)/T))cur=nw;else{x[i]=ox;y[i]=oy;}}
  if(cur>best){best=cur;memcpy(bx,x,sizeof x);memcpy(by,y,sizeof y);}}
 printf("%s n=%d best %.2f (e-4) per point %.2f\n",v[1],n,best,best/n);for(int i=0;i<n;i++)printf("(%.3f,%.3f) ",bx[i]-bx[0],by[i]-by[0]);puts("");}
