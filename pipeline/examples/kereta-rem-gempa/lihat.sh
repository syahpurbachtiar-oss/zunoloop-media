#!/bin/bash
# lihat.sh "0,1,13" .55 [lebar] -> /tmp/v.jpg
cd /home/claude/zl/kereta; python3 build.py; timeout 590 python3 try.py "$1" "$2" || exit 1
python3 - "$1" "$2" "${3:-400}" <<'P'
import sys
from PIL import Image
import glob
ks=range(40) if sys.argv[1]=='all' else [int(x) for x in sys.argv[1].split(',')];w=int(sys.argv[3]);f=[]
for k in ks:
    for t in sys.argv[2].split(','): f+=glob.glob(f'preview/k{k:02d}_{int(float(t)*100):02d}.png')
n=max(1,2000//w);n=min(n,len(f));h=w*16//9
pp=n*max(1,1500//h)
for p in range(0,len(f),pp):
    q=f[p:p+pp];im=Image.new('RGB',(w*n,h*((len(q)+n-1)//n)))
    for i,x in enumerate(q):im.paste(Image.open(x).convert('RGB').resize((w,h)),(w*(i%n),h*(i//n)))
    im.save(f'/tmp/v{p//pp}.jpg',quality=88);print(f'/tmp/v{p//pp}.jpg',[x[8:14] for x in q])
P
