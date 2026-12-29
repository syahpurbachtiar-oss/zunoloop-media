// gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp
#include <math.h>
#include <stdlib.h>
typedef struct{int type,mode,n,off;float k;float lo[3],hi[3];}Op;
static inline float ell(float x,float y,float z,float a,float b,float c){float k0=sqrtf(x*x/(a*a)+y*y/(b*b)+z*z/(c*c)),k1=sqrtf(x*x/(a*a*a*a)+y*y/(b*b*b*b)+z*z/(c*c*c*c));return k1<1e-9f?-fminf(a,fminf(b,c)):k0*(k0-1)/k1;}
static float evalop(const Op*o,const float*D,float x,float y,float z){const float*p=D+o->off;
 if(o->type==0){float dx=x-p[0],dy=y-p[1],dz=z-p[2];const float*R=p+6;return ell(R[0]*dx+R[1]*dy+R[2]*dz,R[3]*dx+R[4]*dy+R[5]*dz,R[6]*dx+R[7]*dy+R[8]*dz,p[3],p[4],p[5]);}
 /* generalised cylinder: stasiun x,y,z,a,b,egg ; sumbu lateral lx,ly,lz di 3 angka pertama */
 float L0=p[0],L1=p[1],L2=p[2],best=1e9f;const float*s=p+3;
 for(int i=0;i<o->n-1;i++){const float*A=s+i*6,*B=A+6;float tx=B[0]-A[0],ty=B[1]-A[1],tz=B[2]-A[2],ll=tx*tx+ty*ty+tz*tz,len=sqrtf(ll);
  float t=((x-A[0])*tx+(y-A[1])*ty+(z-A[2])*tz)/ll;float tc=t<0?0:t>1?1:t;
  float a=A[3]+(B[3]-A[3])*tc,b=A[4]+(B[4]-A[4])*tc,e=A[5]+(B[5]-A[5])*tc;
  float dx=x-(A[0]+tx*tc),dy=y-(A[1]+ty*tc),dz=z-(A[2]+tz*tc);
  float ux=tx/len,uy=ty/len,uz=tz/len; /* normal dalam bidang = L x T */
  float nx=L1*uz-L2*uy,ny=L2*ux-L0*uz,nz=L0*uy-L1*ux;float nl=sqrtf(nx*nx+ny*ny+nz*nz)+1e-9f;nx/=nl;ny/=nl;nz/=nl;
  float bx=uy*nz-uz*ny,by=uz*nx-ux*nz,bz=ux*ny-uy*nx;
  float v=dx*nx+dy*ny+dz*nz,w=dx*bx+dy*by+dz*bz,q=dx*ux+dy*uy+dz*uz;
  float be=b*(1-e*fmaxf(-1,fminf(1,v/a)));if(be<b*.25f)be=b*.25f;float d=ell(q,v,w,fminf(a,b),a,be);if(d<best)best=d;}
 return best;}
void field(const Op*ops,int no,const float*D,const float*org,float h,int nx,int ny,int nz,float*out){
 #pragma omp parallel for schedule(dynamic,2)
 for(int i=0;i<nx;i++)for(int j=0;j<ny;j++)for(int k=0;k<nz;k++){float x=org[0]+i*h,y=org[1]+j*h,z=org[2]+k*h,d=.25f;
  for(int q=0;q<no;q++){const Op*o=ops+q;float m=o->k+.03f;if(o->mode==1)m=o->k+.004f;
   if(x<o->lo[0]-m||x>o->hi[0]+m||y<o->lo[1]-m||y>o->hi[1]+m||z<o->lo[2]-m||z>o->hi[2]+m)continue;
   float e=evalop(o,D,x,y,z),K=o->k;
   if(o->mode==0){float g=fmaxf(K-fabsf(d-e),0)/K;d=fminf(d,e)-g*g*K*.25f;}
   else{float c=-e;float g=fmaxf(K-fabsf(d-c),0)/K;d=fmaxf(d,c)+g*g*K*.25f;}}
  out[((size_t)i*ny+j)*nz+k]=d;}}
