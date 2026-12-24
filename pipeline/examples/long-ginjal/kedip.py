import subprocess,numpy as np,json
w,h=160,90;p=subprocess.Popen(['ffmpeg','-v','error','-i','long-ginjal.mp4','-vf',f'scale={w}:{h}:flags=area,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
F=[]
while True:
    b=p.stdout.read(w*h*3)
    if len(b)<w*h*3:break
    F.append(np.frombuffer(b,np.uint8).reshape(h,w,3))
F=np.array(F,dtype=np.int16);print(len(F))
d1=np.array([np.abs(F[i]-F[i-1]).mean() for i in range(1,len(F))]);d2=np.array([np.abs(F[i+1]-F[i-1]).mean() for i in range(1,len(F)-1)])
sp=[(round(i/30,2),round(float(d1[i-1]),1),round(float(d2[i-1]),1)) for i in range(2,len(F)-1) if d1[i-1]>2.5 and d1[i]>2.5 and d2[i-1]<.5*min(d1[i-1],d1[i])]
print('kedip',len(sp),sp[:40])
cuts=[t for t in json.load(open('ev.json'))[1]];W=json.load(open('ev.json'))[2]
j=[(round(i/30,2),round(float(d1[i-1]),1)) for i in range(2,len(F)) if d1[i-1]>14 and min(abs(i/30-c) for c in cuts)>.05 and min(abs(i/30-c-.25) for c in W+[15.75,20.17,33.3,41.2])>.35]
print('lompat bukan di potongan',len(j),j[:40])
st=[];r=0
for i,v in enumerate(d1):
    if v<.05:r+=1
    else:
        if r>45:st.append((round((i-r)/30,1),round(r/30,1)))
        r=0
print('diam >1,5 dtk',st)
