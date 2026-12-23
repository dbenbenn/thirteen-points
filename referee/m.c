#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NC 10
#define NT 2880
double caps[NC]={.022,.024,.026,.027,.028,.029,.030,.031,.032,.034};
static double ct[NT],st[NT],h2[NT]; 
static void KE(double x,double y,double*K,double*E){ // adds
  static double inv[NT]; double s3=sqrt(3);
  double j=round(y/s3); x-=j;y-=s3*j; x-=2*round(x/2);
  for(int t=0;t<NT;t++)inv[t]=0; // max of 2 u.c/|c|^2
  for(int m=-4;m<=4;m++)for(int n=-3;n<=3;n++){double a=x+2*m+n,b=y+s3*n,q=a*a+b*b; if(q>5.4)continue; if(q<1e-24){for(int t=0;t<NT;t++)inv[t]=1e9;continue;}
    double A=2*a/q,B=2*b/q; for(int t=0;t<NT;t++){double v=A*ct[t]+B*st[t]; inv[t]=v>inv[t]?v:inv[t];}}
  for(int c=0;c<NC;c++){double T0=1+2*caps[c],k=0,e=0; for(int t=0;t<NT;t++){double r2=inv[t]>0?1/(inv[t]*inv[t]):1e9,T=T0<h2[t]?T0:h2[t],m=r2<h2[t]?r2:h2[t];
     k+=(r2>=1&&m<T)?T-m:0; e+=m>T?m-T:0;} K[c]+=k*M_PI/NT;E[c]+=e*M_PI/NT;}
}
int main(int ac,char**av){ for(int t=0;t<NT;t++){double th=(t+.5)*2*M_PI/NT;ct[t]=cos(th);st[t]=sin(th);double f=fmod(th+M_PI/6,M_PI/3)-M_PI/6;h2[t]=1/(cos(f)*cos(f));}
  double r;int na; if(ac>1){int N=atoi(av[1]);double K[NC]={0},E[NC]={0};for(int i=0;i<N;i++)for(int j=0;j<N;j++)KE(2*(i+.5)/N,sqrt(3)*(j+.5)/N,K,E);for(int c=0;c<NC;c++)printf("%g torusK %.3f E %.3f\n",caps[c],K[c]/N/N*1e4,E[c]/N/N*1e4);return 0;}
  while(scanf("%lf %d",&r,&na)==2){double K[NC]={0},E[NC]={0};for(int a=0;a<na;a++){double al=(a+.5)*M_PI/6/na;KE(r*cos(al),r*sin(al),K,E);}printf("%.9g",r);for(int c=0;c<NC;c++)printf(" %.8g",K[c]/na*1e4);for(int c=0;c<NC;c++)printf(" %.8g",E[c]/na*1e4);puts("");}}
