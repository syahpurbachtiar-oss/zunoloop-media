"""Lembar audit dari mp4 akhir: 2 frame per kalimat (30% & 80%), 1 gambar. Pakai: shotsheet.py W [mp4] -> /tmp/ss_<nama>.png"""
import sys,json,subprocess,os
from PIL import Image,ImageDraw
W=sys.argv[1].rstrip('/');V=sys.argv[2] if len(sys.argv)>2 else W+'/final.mp4'
d=json.load(open(W+'/data.json'));S,D=d['starts'],d['durs']
off=float(sys.argv[3]) if len(sys.argv)>3 else 0.4   # sampul 0.4 dtk di depan final.mp4
ts=[];[ts.extend([S[i]+D[i]*.3+off,S[i]+D[i]*.8+off]) for i in range(len(S))]
wh=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',V]).decode().strip().split(',')
tw,th=(200,356) if int(wh[0])<int(wh[1]) else (400,225);cols=10 if tw==200 else 5;rows=(len(ts)+cols-1)//cols
o=Image.new('RGB',(cols*tw,rows*th),'white');dr=ImageDraw.Draw(o)
for k,t in enumerate(ts):
    f=f'/tmp/_ss{k}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',V,'-frames:v','1','-vf',f'scale={tw}:{th}',f],check=True)
    im=Image.open(f);x,y=(k%cols)*tw,(k//cols)*th;o.paste(im,(x,y));dr.rectangle([x,y,x+44,y+14],fill='black');dr.text((x+2,y+1),f'{k//2+1}{"ab"[k%2]} {t:.0f}s',fill='yellow')
out=f'/tmp/ss_{os.path.basename(W)}.png';o.save(out);print(out)
