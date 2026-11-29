#!/bin/bash
# pratinjau semua shot segmen 16:9 → /tmp/pv_<seg>.png
W=/home/claude/zl/long/$1
T=$(cd /home/claude/zl/exp && python3 jsersh.py $W 1 2>&1 | grep '^SH' | python3 -c "import sys,json;a=json.loads(sys.stdin.read()[3:]);print(','.join(str(round((x[0]+x[1])/2,2)) for x in a))")
cd /home/claude/zunoloop-media && ZL_LAND=1 python3 pipeline/render.py $W shot $T > /dev/null 2>&1
python3 - "$W" "$1" "$T" <<'PY'
import sys,glob
from PIL import Image, ImageDraw
W,seg,T=sys.argv[1:4];ts=T.split(',');n=len(ts);cols=4;rows=(n+cols-1)//cols
c=Image.new('RGB',(cols*480,rows*270))
for i in range(n):
  im=Image.open(f'{W}/preview/s{i}.png').resize((480,270));ImageDraw.Draw(im).text((400,250),ts[i],fill='yellow');c.paste(im,((i%cols)*480,(i//cols)*270))
c.save(f'/tmp/pv_{seg}.png');print(seg,n,'shot')
PY
