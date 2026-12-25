"""waktu tiap kata: frasa (tanda baca) dicocokkan ke jeda (DP), di dalam frasa dibagi menurut huruf → data.json T[k].w=[[kata,t],…]"""
import json,re,subprocess,math
d=json.load(open('data.json'));NUM=lambda w:len(re.sub(r'[^\w]','',w))+1
for k,v in d['T'].items():
    f=f'sp/{k}.wav';D=v['e']-v['t'];P=[];cur=[]
    for w in v['l'].split():
        cur.append(w)
        if re.search(r'[.,?!:…]$',w):P.append(cur);cur=[]
    if cur:P.append(cur)
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=noise=-34dB:d=0.05','-f','null','-'],capture_output=True,text=True).stderr
    a=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',e)];b=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',e)]
    G=[(x,y) for x,y in zip(a,b) if x>.1 and y<D-.1];n=len(P);W=[sum(map(NUM,p)) for p in P];S=sum(W);sp=D-sum(y-x for x,y in G if y-x>.15)
    # DP: batas frasa i (0..n-2) ← gap j ; boleh lewat (tanpa gap) dgn hukuman
    best={(-1,-1):(0,[],0.0)}
    st=[(0.0,0.0,[])] # cost, waktu mulai, daftar batas
    for i in range(n-1):
        nx=[]
        for c,t0,L in st:
            ex=W[i]*sp/S
            for x,y in G:
                if x<=t0+.08:continue
                r=(x-t0)/ex
                if not .35<r<2.6:continue
                nx.append((c+2.2*abs(math.log(r))-2.2*min(.6,y-x),y,L+[y]))
            nx.append((c+1.2,t0+ex,L+[t0+ex]))
        nx.sort(key=lambda q:q[0]);st=nx[:60]
    fin=min(st,key=lambda q:q[0]+2.2*abs(math.log(max(.05,D-q[1])/(W[-1]*sp/S))))
    B=[0.0]+fin[2];w=[]
    for i,p in enumerate(P):
        t0=B[i];nxs=B[i+1] if i+1<n else D
        g=[x for x,y in G if abs(y-nxs)<.02];t1=g[0] if g and i+1<n else nxs;q=0
        for x in p:w.append([x,round(v['t']+t0+(t1-t0)*q/W[i],2)]);q+=NUM(x)
    v['w']=w
json.dump(d,open('data.json','w'),ensure_ascii=False,indent=0)
for k,v in d['T'].items():print(k,round(v['t'],2),round(v['e'],2),' '.join(f"{a}·{b:.1f}" for a,b in v['w']))
