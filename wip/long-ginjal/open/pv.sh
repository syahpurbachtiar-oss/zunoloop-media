#!/bin/bash
# pv.sh "t t t" out.png cols
cd /home/claude/zl/ginjal-long/open && cat 1head.js 2kit.js 3sets.js 4shots.js > scene.html
T=$(echo $1 | tr ' ' ','); ZL_LAND=1 timeout 500 python3 /home/claude/zunoloop-media/pipeline/render.py $PWD shot $T > pv.log 2>&1; grep -iE "error" pv.log | cut -c1-600
python3 - "$1" "$2" "${3:-3}" <<'P'
import sys;from PIL import Image
n=len(sys.argv[1].split());c=int(sys.argv[3]);w,h=640,360
O=Image.new('RGB',(w*min(c,n),h*((n+c-1)//c)))
for i in range(n): O.paste(Image.open(f'preview/s{i}.png').convert('RGB').resize((w,h),Image.LANCZOS),(w*(i%c),h*(i//c)))
O.save(sys.argv[2])
P
