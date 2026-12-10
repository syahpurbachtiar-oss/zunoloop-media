"""Poligon daratan Natural Earth → konstanta JS koordinat kanvas (equirectangular).
Pakai: geo_js.py SRC.geojson NAMA LON0 LAT0 PXPERDEG W H [eps] [lonwrap]  (lonwrap=1: bujur barat +360 utk peta Pasifik)"""
import json,math,sys
src,name,L0,T0,K,W,H=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8]);eps=float(sys.argv[8]) if len(sys.argv)>8 else 1.2;wrap=len(sys.argv)>9 and sys.argv[9]=='1'
def dp(pts,eps):
    if len(pts)<3: return pts
    a,b=pts[0],pts[-1];dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy);i,dm=0,0
    for k in range(1,len(pts)-1):
        d=abs(dy*(pts[k][0]-a[0])-dx*(pts[k][1]-a[1]))/L if L>1e-9 else math.hypot(pts[k][0]-a[0],pts[k][1]-a[1])
        if d>dm:i,dm=k,d
    return dp(pts[:i+1],eps)[:-1]+dp(pts[i:],eps) if dm>eps else [a,b]
def clip(pts,x0,y0,x1,y1):
    def cl(P,inside,inter):
        out=[]
        for i in range(len(P)):
            a,b=P[i-1],P[i]
            if inside(b):
                if not inside(a): out.append(inter(a,b))
                out.append(b)
            elif inside(a): out.append(inter(a,b))
        return out
    for ax,v,ge in ((0,x0,1),(0,x1,0),(1,y0,1),(1,y1,0)):
        ins=(lambda p,ax=ax,v=v,ge=ge:p[ax]>=v if ge else p[ax]<=v)
        def it(a,b,ax=ax,v=v):
            t=(v-a[ax])/(b[ax]-a[ax]); return (a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]))
        pts=cl(pts,ins,it)
        if not pts: return []
    return pts
out=[]
for f in json.load(open(src))['features']:
    g=f['geometry'];P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for poly in P:
        r=poly[0][:-1]
        if wrap and max(p[0] for p in r)<0: r=[(p[0]+360,p[1]) for p in r]
        pts=[((lo-L0)*K,(T0-la)*K) for lo,la in r]
        xs=[p[0] for p in pts];ys=[p[1] for p in pts]
        if max(xs)<0 or min(xs)>W or max(ys)<0 or min(ys)>H: continue
        if (max(xs)-min(xs))<3 and (max(ys)-min(ys))<3: continue
        pts=clip(pts,-40,-40,W+40,H+40)
        if len(pts)<3: continue
        h=len(pts)//2;s=dp(pts[:h+1],eps)[:-1]+dp(pts[h:]+[pts[0]],eps)[:-1]
        if len(s)>=3: out.append([[round(x),round(y)] for x,y in s])
print(f'const {name}='+json.dumps(out,separators=(',',':'))+f'; // daratan Natural Earth ({src.split("/")[-1]}), x=(lon-{L0})*{K}, y=({T0}-lat)*{K}')
