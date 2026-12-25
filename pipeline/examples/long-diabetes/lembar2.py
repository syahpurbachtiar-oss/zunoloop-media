"""tiap adegan: 3 titik (0.12, tengah, akhir-0.1) → lembar"""
import sys
a,b,o=sys.argv[1:4];sys.argv=['x','none'];exec(open('r2.py').read().split("M=sys.argv[1]")[0])
from PIL import ImageDraw
S=json.load(open('ev.json'))[1]+[__import__('json').load(open('data.json'))['total']]
T=[]
for s,e in zip(S,S[1:]):
    if float(a)<=s<float(b):T+= [s+.15,s+(e-s)*.5,e-.08] if e-s<4.5 else [s+.15,s+(e-s)*.33,s+(e-s)*.66,e-.08]
build('sc_pv.html');n=len(T);c=8;w,h=320,180;O=Image.new('RGB',(w*c,h*((n+c-1)//c)))
def cb(i,x):
    im=Image.open(io.BytesIO(x)).resize((w,h),Image.LANCZOS);ImageDraw.Draw(im).text((4,2),f'{T[i]:.1f}',fill='yellow',stroke_width=2,stroke_fill='black');O.paste(im,(w*(i%c),h*(i//c)))
asyncio.run(run(list(enumerate(T)),'sc_pv.html',cb));O.save(o,quality=90);print(n)
