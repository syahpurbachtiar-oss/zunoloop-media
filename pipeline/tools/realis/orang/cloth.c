// PBD kain: gcc -O3 -march=native -ffast-math -shared -fPIC cloth.c -o cloth.so -lm
#include <math.h>
#include <stdlib.h>
#include <string.h>
typedef float R;
// body: nb verts posisi/normal; grid hash
static int *head=0,*nxt=0;static int HN=1<<17;static inline unsigned hs(int a,int b,int c){return ((unsigned)(a*73856093)^(unsigned)(b*19349663)^(unsigned)(c*83492791))&(HN-1);}
static void build(const R*b,int nb,R h){if(!head)head=malloc(sizeof(int)*HN);nxt=realloc(nxt,sizeof(int)*nb);memset(head,-1,sizeof(int)*HN);for(int i=0;i<nb;i++){unsigned k=hs(floorf(b[3*i]/h),floorf(b[3*i+1]/h),floorf(b[3*i+2]/h));nxt[i]=head[k];head[k]=i;}}
static int near_(const R*b,R h,const R*p){int cx=floorf(p[0]/h),cy=floorf(p[1]/h),cz=floorf(p[2]/h),bi=-1;R bd=h*h;for(int a=-1;a<2;a++)for(int c=-1;c<2;c++)for(int d=-1;d<2;d++){for(int i=head[hs(cx+a,cy+c,cz+d)];i>=0;i=nxt[i]){R x=p[0]-b[3*i],y=p[1]-b[3*i+1],z=p[2]-b[3*i+2],q=x*x+y*y+z*z;if(q<bd){bd=q;bi=i;}}}return bi;}
void step(R*x,R*v,const R*w,int n,const int*ci,const R*cl,const R*ck,int nc,const R*B,const R*BN,int nb,R eps,R g,R damp,int sub,int it,R dt,R fric){
 R h=.03f;build(B,nb,h);R*o=malloc(sizeof(R)*3*n);int*ni=malloc(sizeof(int)*n);
 for(int s=0;s<sub;s++){memcpy(o,x,sizeof(R)*3*n);for(int i=0;i<n;i++)if(w[i]>0){v[3*i+1]-=g*dt;for(int k=0;k<3;k++){v[3*i+k]*=damp;x[3*i+k]+=v[3*i+k]*dt;}}
  for(int i=0;i<n;i++)ni[i]=w[i]>0?near_(B,h,x+3*i):-1;
  for(int t=0;t<it;t++){for(int c=0;c<nc;c++){int a=ci[2*c],b=ci[2*c+1];R wa=w[a],wb=w[b],W=wa+wb;if(W<=0)continue;R dx=x[3*a]-x[3*b],dy=x[3*a+1]-x[3*b+1],dz=x[3*a+2]-x[3*b+2],L=sqrtf(dx*dx+dy*dy+dz*dz)+1e-9f,k=ck[c]*(L-cl[c])/L/W;if(ck[c]<.3f&&L>cl[c])k*=.3f;x[3*a]-=wa*k*dx;x[3*a+1]-=wa*k*dy;x[3*a+2]-=wa*k*dz;x[3*b]+=wb*k*dx;x[3*b+1]+=wb*k*dy;x[3*b+2]+=wb*k*dz;}
   for(int i=0;i<n;i++)if(ni[i]>=0){const R*b=B+3*ni[i],*q=BN+3*ni[i];R d=(x[3*i]-b[0])*q[0]+(x[3*i+1]-b[1])*q[1]+(x[3*i+2]-b[2])*q[2];if(d<eps){d=eps-d;for(int k=0;k<3;k++)x[3*i+k]+=d*q[k];if(t==it-1)for(int k=0;k<3;k++)o[3*i+k]+=(x[3*i+k]-o[3*i+k])*fric;}}}
  for(int i=0;i<n;i++)if(w[i]>0)for(int k=0;k<3;k++)v[3*i+k]=(x[3*i+k]-o[3*i+k])/dt;}
 free(o);free(ni);}
