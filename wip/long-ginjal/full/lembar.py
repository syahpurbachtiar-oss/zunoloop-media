import sys;from PIL import Image,ImageDraw
a,b,st,c,o=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
import os
T=[];t=a
while t<b:
    if os.path.exists(f'frames/{round(t*30):05d}.jpg'):T.append(t)
    t+=st
w,h=400,225;O=Image.new('RGB',(w*c,h*((len(T)+c-1)//c)))
for i,t in enumerate(T):
    im=Image.open(f'frames/{round(t*30):05d}.jpg');im.draft('RGB',(960,540));im=im.convert('RGB').resize((w,h));ImageDraw.Draw(im).text((4,2),f'{t:.1f}',fill='yellow',stroke_width=2,stroke_fill='black');O.paste(im,(w*(i%c),h*(i//c)))
O.save(o)
