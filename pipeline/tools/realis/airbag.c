// kantong udara: kain tak-mulur (PBD) + tekanan gas + tabrakan setir/boneka. gcc -O3 -march=native -ffast-math -shared -fPIC airbag.c -o airbag.so -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float R;
#define HN (1<<16)
static int *head=0,*nxt=0;static inline unsigned hs(int a,int b,int c){return ((unsigned)(a*73856093)^(unsigned)(b*19349663)^(unsigned)(c*83492791))&(HN-1);}
static void build(const R*b,int nb,R h){if(!head)head=malloc(sizeof(int)*HN);nxt=realloc(nxt,sizeof(int)*nb);memset(head,-1,sizeof(int)*HN);for(int i=0;i<nb;i++){unsigned k=hs(floorf(b[3*i]/h),floorf(b[3*i+1]/h),floorf(b[3*i+2]/h));nxt[i]=head[k];head[k]=i;}}
static int near_(const R*b,R h,const R*p){int cx=floorf(p[0]/h),cy=floorf(p[1]/h),cz=floorf(p[2]/h),bi=-1;R bd=h*h;for(int a=-1;a<2;a++)for(int c=-1;c<2;c++)for(int d=-1;d<2;d++)for(int i=head[hs(cx+a,cy+c,cz+d)];i>=0;i=nxt[i]){R x=p[0]-b[3*i],y=p[1]-b[3*i+1],z=p[2]-b[3*i+2],q=x*x+y*y+z*z;if(q<bd){bd=q;bi=i;}}return bi;}
R volume(const R*x,const int*F,int nf){double v=0;for(int f=0;f<nf;f++){const R*a=x+3*F[3*f],*b=x+3*F[3*f+1],*c=x+3*F[3*f+2];v+=a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]);}return v/6;}
// koordinat lokal setir: z ke arah sopir; B/BN badan dalam koordinat yang sama
void sim(R*x,R*v,const R*w,int n,const int*ci,const R*cl,const R*ck,int nc,const int*F,int nf,R p,R mass,const R*B,const R*BN,int nb,const R*g,R dt,int sub,int it,R damp,R vmax,R RS,R rS,R hub,R zhub,R zmouth,R eps,R fric){
 R hh=.03f;if(nb)build(B,nb,hh);R*o=malloc(12*n),*f=malloc(12*n);int*ni=malloc(4*n);
 for(int s=0;s<sub;s++){memcpy(o,x,12*n);memset(f,0,12*n);
  for(int t=0;t<nf;t++){const R*a=x+3*F[3*t],*b=x+3*F[3*t+1],*c=x+3*F[3*t+2];R e1[3],e2[3],q[3];for(int k=0;k<3;k++){e1[k]=b[k]-a[k];e2[k]=c[k]-a[k];}q[0]=e1[1]*e2[2]-e1[2]*e2[1];q[1]=e1[2]*e2[0]-e1[0]*e2[2];q[2]=e1[0]*e2[1]-e1[1]*e2[0];for(int j=0;j<3;j++)for(int k=0;k<3;k++)f[3*F[3*t+j]+k]+=q[k]*p/6;}
  for(int i=0;i<n;i++)if(w[i]>0){R q=0;for(int k=0;k<3;k++){v[3*i+k]=v[3*i+k]*damp+(f[3*i+k]/mass+g[k])*dt;q+=v[3*i+k]*v[3*i+k];}q=sqrtf(q);if(q>vmax)for(int k=0;k<3;k++)v[3*i+k]*=vmax/q;for(int k=0;k<3;k++)x[3*i+k]+=v[3*i+k]*dt;}
  for(int i=0;i<n;i++)ni[i]=(nb&&w[i]>0)?near_(B,hh,x+3*i):-1;
  for(int t=0;t<it;t++){
   for(int c=0;c<nc;c++){int a=ci[2*c],b=ci[2*c+1];R W=w[a]+w[b];if(W<=0)continue;R dx=x[3*a]-x[3*b],dy=x[3*a+1]-x[3*b+1],dz=x[3*a+2]-x[3*b+2],L=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f,k;if(L>cl[c])k=(ck[c]>0?ck[c]:1)*(L-cl[c])/L/W;else if(ck[c]>0)k=.06f*(L-cl[c])/L/W;else continue;R A=w[a]*k,Q=w[b]*k;x[3*a]-=A*dx;x[3*a+1]-=A*dy;x[3*a+2]-=A*dz;x[3*b]+=Q*dx;x[3*b+1]+=Q*dy;x[3*b+2]+=Q*dz;}
   for(int i=0;i<n;i++)if(w[i]>0){R*q=x+3*i,rh=sqrtf(q[0]*q[0]+q[1]*q[1])+1e-9f;int hit=0;
    if(ni[i]>=0){const R*b=B+3*ni[i],*m=BN+3*ni[i];R d=(q[0]-b[0])*m[0]+(q[1]-b[1])*m[1]+(q[2]-b[2])*m[2];if(d<eps){d=eps-d;if(d<.05f){for(int k=0;k<3;k++)q[k]+=d*m[k];hit=1;}}}
    R dr=rh-RS,d=sqrtf(dr*dr+q[2]*q[2])+1e-9f;if(d<rS+eps){R k=(rS+eps)/d;R nr=RS+dr*k;q[0]*=nr/rh;q[1]*=nr/rh;q[2]*=k;hit=1;}
    if(rh<RS){R z0=rh<hub?zmouth:zhub;if(rh>hub&&rh<hub+.01f&&q[2]<zhub&&q[2]<zhub-.006f){q[0]*=hub/rh;q[1]*=hub/rh;}else if(q[2]<z0){q[2]=z0;hit=1;}}
    if(hit&&t==it-1)for(int k=0;k<3;k++)o[3*i+k]+=(q[k]-o[3*i+k])*fric;}}
  for(int i=0;i<n;i++)if(w[i]>0)for(int k=0;k<3;k++)v[3*i+k]=(x[3*i+k]-o[3*i+k])/dt;}
 free(o);free(f);free(ni);}
