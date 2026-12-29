import subprocess,numpy as np,sys
from PIL import Image,ImageDraw
V='final.mp4';GH,GW=640,360;ss,T=float(sys.argv[1]),float(sys.argv[2])
raw=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(T),"-i",V,"-vf",f"scale={GW}:{GH},format=gray","-f","rawvideo","-"],capture_output=True).stdout
G=np.frombuffer(raw,np.uint8).reshape(-1,GH,GW).astype(np.float32)
run=np.zeros((40,45),int);hit={}
for i in range(1,len(G)-2):
    d1,d2,d3=G[i]-G[i-1],G[i+1]-G[i],G[i+2]-G[i+1]
    if max(abs(d1).mean(),abs(d2).mean(),abs(d3).mean())>12: run[:]=0;continue
    o=(d1*d2<0)&(d2*d3<0)&(abs(d1)>10)&(abs(d2)>10)&(abs(d3)>10)&(abs(G[i+1]-G[i-1])<5)&(abs(G[i+2]-G[i])<5)
    run=np.where(o.reshape(40,16,45,8).mean(axis=(1,3))>.08,run+1,0)
    for r,c in np.argwhere(run>=6): hit.setdefault((int(r),int(c)),[]).append(i)
print(hit)
im=Image.new('L',(1980,190*max(1,min(5,len(hit)))))
for j,((r,c),L) in enumerate(list(hit.items())[:5]):
    for k in range(8):
        y,x=r*16+8,c*8+4;f=L[0]-5+k;crop=G[f][max(0,y-30):y+30,max(0,x-40):x+40]
        im.paste(Image.fromarray(crop.astype(np.uint8)).resize((245,185)),(k*247,j*190))
im.save('/tmp/f.jpg')
