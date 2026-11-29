import sys,glob
from PIL import Image
seg=sys.argv[1];fs=sorted(glob.glob(f'/home/claude/zl/long/{seg}/qc/sheet_*.png'))
W=1920;h=432;c=Image.new('RGB',(W,h*len(fs)))
for j,f in enumerate(fs): c.paste(Image.open(f).resize((W,h)),(0,j*h))
c.save(f'/tmp/sh_{seg}.png');print(len(fs))
