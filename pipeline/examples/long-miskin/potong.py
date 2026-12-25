import json,re,subprocess,math,sys
def silan(f,db=-38,d=.14):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',f'silencedetect=noise={db}dB:d={d}','-f','null','-'],capture_output=True,text=True).stderr
    a=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)];b=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)];return list(zip(a,b))
for g in sys.argv[1:]:
    L=json.load(open(f'{g}/data.json'))['lines'];f=f'{g}/full.wav'
    D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    G=[(a,b) for a,b in silan(f) if a>.3 and b<D-.3]
    cp=lambda s:len(re.sub(r'[^\w]','',s))+.6*s.count(' ')+4.5*len(re.findall(r'[.?!:…]',s))+2*s.count(',')
    W=[cp(l) for l in L];r=D/sum(W);n=len(L)
    st={(0.0,):0};cur=[(0,0.0,[])]
    for i in range(n-1):
        nx={}
        for c,t0,B in cur:
            for a,b in G:
                m=(a+b)/2
                if m<=t0+.4:continue
                q=(m-t0)/(W[i]*r)
                if not .5<q<2:continue
                k=c+7*abs(math.log(q))**1.5-2.6*min(1.1,b-a)
                if m not in nx or k<nx[m][0]:nx[m]=(k,m,B+[(a,b)])
        cur=sorted(nx.values())[:200]
    best=min(cur,key=lambda q:q[0]+7*abs(math.log((D-q[1])/(W[-1]*r)))**1.5);B=best[2];t=0
    print(g,round(D,1),'biaya',round(best[0],1))
    for i,l in enumerate(L):
        e=(B[i][0]+B[i][1])/2 if i<n-1 else D
        print(f' {i+1:2d} {t:6.2f}-{e:6.2f} {(e-t)/(W[i]*r):.2f} jeda {B[i][1]-B[i][0] if i<n-1 else 0:.2f} {l[:44]}')
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-to',str(e),'-i',f,'-b:a','192k',f'{g}/mp3/{i+1:02d}.mp3'],check=True);t=e
