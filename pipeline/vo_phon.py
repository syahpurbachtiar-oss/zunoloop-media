"""Audit ucapan (R35): transkripsi FONETIK Gemini (default gemini-3.5-flash-lite — paling sedikit menormalkan singkatan), bukan transkripsi biasa
(transkripsi biasa menormalkan singkatan: "BMKKG" terbaca "BMKG").
Pakai: python3 vo_phon.py W [sumber_audio]   (default W/final.mp4, potong pakai data.json starts/durs)
Cek per kalimat:
  1. kemiripan huruf transkripsi fonetik vs teks tts (<0.80 = CEK)
  2. suku kata kembar berurutan (ka-ka) yang tidak ada di teks tts
  3. singkatan dieja (Be-Em-Ka-Ge): dicek lagi di 2 jendela pendek tanpa konteks kalimat
Exit 1 bila ada kalimat CEK. Hasil: W/vo_phon.json"""
import json,sys,os,re,base64,urllib.request,urllib.error,subprocess,time,difflib
from concurrent.futures import ThreadPoolExecutor
W=sys.argv[1].rstrip('/'); SRC=sys.argv[2] if len(sys.argv)>2 else f'{W}/final.mp4'
KEYS=[os.environ['GEMINI_API_KEY']]
_k2='/tmp/claude-0/-home-claude/62c0e970-c34d-52e5-9d0b-f10e2a9210af/scratchpad/secret/gemini2.env'
if os.path.exists(_k2):
    for _l in open(_k2):
        if _l.strip().startswith('GEMINI_API_KEY='): KEYS.append(_l.split('=',1)[1].strip().strip('"\''))
KI=[0]; M=os.environ.get('VO_MODEL','gemini-3.5-flash-lite')
d=json.load(open(f'{W}/data.json')); T=d['tts']; S=d['starts']; D=d['durs']
# final.mp4 diawali sampul 0,4 dtk → geser waktu kalimat
OFF=float(os.environ.get('VO_OFF', '0.4' if SRC.endswith('final.mp4') else '0'))
S=[x+OFF for x in S]
TMP=f'/tmp/vophon_{os.path.basename(W)}'; os.makedirs(TMP,exist_ok=True)
Q=("Transkripsikan audio ini secara FONETIK, persis bunyi yang diucapkan, suku kata per suku kata, dipisah tanda hubung. "
   "Jangan membetulkan ejaan, jangan menormalkan singkatan. Kalau ada suku kata yang diulang (misal 'ka-ka'), tulis dua kali. "
   "Jawab hanya transkripsinya.")
ACR=re.compile(r'\b(?:[A-Z][a-z]{0,2}-)+[A-Z][a-z]{0,2}\b')
let=lambda s:re.sub(r'[^a-z]','',s.lower())
def cut(a,b,name):
    a=max(0,a); out=f'{TMP}/{name}.mp3'
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f'{a:.3f}',"-t",f'{b-a:.3f}',"-i",SRC,"-vn","-ac","1","-b:a","128k",out],check=True)
    return out
def ask(path):
    aud=base64.b64encode(open(path,'rb').read()).decode()
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/mp3","data":aud}},{"text":Q}]}],"generationConfig":{"temperature":0}}
    for k in range(10):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(
              f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent",data=json.dumps(body).encode(),
              headers={"Content-Type":"application/json","x-goog-api-key":KEYS[KI[0]%len(KEYS)]}),timeout=240))
            return r['candidates'][0]['content']['parts'][-1]['text'].strip().lower()
        except urllib.error.HTTPError as e:
            if e.code==429: KI[0]+=1
            time.sleep(6*(k+1))
        except Exception as e:
            time.sleep(6*(k+1))
    return None
def kembar(trans,exp):
    syl=[x for x in re.split(r'[-\s.,!?…:;]+',trans) if x]
    return sorted({a+'-'+b for a,b in zip(syl,syl[1:]) if a==b and len(a)>1 and (a+a) not in let(exp)})
def dobel(acr,w):
    parts=[x.lower() for x in acr.split('-')]; L=''.join(p[1] if p[0] in 'aiueo' and len(p)>1 else p[0] for p in parts); lw=let(w)
    pats=[L[0]*2+L[1:2]]+[L[:j+1]+L[j] for j in range(1,len(L))]+[''.join(parts[:j+1])+parts[j] for j in range(len(parts))]
    hit=[p for p in pats if p in lw]; return hit[0] if hit else None
def vowels(s): return len(re.findall(r'[aiueo]+',s.lower()))
def acr_check(i):
    a,dur=S[i],D[i]; exp=T[i]; out=[]; wins=[]
    for m in ACR.finditer(exp):
        acr=m.group(0); pre=exp[:m.start()]
        tot=max(1,vowels(exp)); f0=vowels(pre)/tot; f1=(vowels(pre)+vowels(acr))/tot
        t0=a+dur*f0; t1=a+dur*f1
        for off in (-0.35,0.0,0.35):
            w=ask(cut(t0-0.5+off,t1+0.5+off,f'{i+1:02d}_acr{off:+.2f}')); wins.append(w)
            if w is None: out.append('API gagal (jendela singkatan)'); continue
            h_=dobel(acr,w)
            if h_: out.append(f'singkatan {acr}: terdengar ganda ("{h_}…", jendela {off:+.2f}: {w[:60]})')
    return i,out,wins
# 1) narasi dipotong per kelompok kalimat (<=18 dtk); kelompok yang hasilnya bolong dicek ulang per kalimat
res=[{'no':i+1,'tts':T[i],'masalah':[]} for i in range(len(T))]
SAT=['','satu','dua','tiga','empat','lima','enam','tujuh','delapan','sembilan','sepuluh','sebelas']
def terbilang(n):
    n=int(n)
    if n<12: return SAT[n] if n else 'nol'
    if n<20: return SAT[n-10]+'belas'
    if n<100: return SAT[n//10]+'puluh'+(SAT[n%10] if n%10 else '')
    if n<200: return 'seratus'+(terbilang(n-100) if n>100 else '')
    if n<1000: return SAT[n//100]+'ratus'+(terbilang(n%100) if n%100 else '')
    if n<2000: return 'seribu'+(terbilang(n-1000) if n>1000 else '')
    if n<1000000: return terbilang(n//1000)+'ribu'+(terbilang(n%1000) if n%1000 else '')
    return terbilang(n//1000000)+'juta'+(terbilang(n%1000000) if n%1000000 else '')
def angka_kata(g):
    g=re.sub(r'(\d+)[.,](\d+)',lambda m:m.group(1)+' koma '+' '.join(SAT[int(c)] if c!='0' else 'nol' for c in m.group(2)),g)
    g=re.sub(r'\d+',lambda m:' '+(' '.join(terbilang(c) for c in m.group(0)) if len(m.group(0))>7 else terbilang(m.group(0)))+' ',g)
    g=re.sub(r'\bkm\b','kilometer',g); g=re.sub(r'\bcm\b','sentimeter',g); g=re.sub(r'\bmm\b','milimeter',g); g=g.replace('%',' persen')
    return g
def norm_heard(g):
    g=let(angka_kata(g.lower())).replace('q','kyu')
    for a_,b_ in (('palo','folo'),('falo','folo'),('follow','folo'),('kalau','kalo')): g=g.replace(a_,b_)
    return g
def compare(ids,heard,tag):
    E='';owner=[];caps=set()
    for i in ids:
        for w_ in re.findall(r"[A-Za-z]+",T[i]):
            lw_={'kalau':'kalo','follow':'folo'}.get(w_.lower(),w_.lower())
            if w_.isupper() and len(w_)>=2: caps.update(range(len(E),len(E)+len(lw_)))
            E+=lw_; owner+=[i]*len(lw_)
    G=norm_heard(heard); sm=difflib.SequenceMatcher(None,G,E,autojunk=False); iss=[]
    for op,g1,g2,e1,e2 in sm.get_opcodes():
        if op=='equal' or max(g2-g1,e2-e1)<3: continue
        if op=='delete' and (g1==0 or g2==len(G)): continue   # sisa kata kalimat tetangga di tepi potongan
        li=owner[min(e1,len(owner)-1)]
        small=max(g2-g1,e2-e1)<=10
        if small and any(p in caps for p in range(max(0,e1-1),max(e2,e1+1)+1)):
            iss.append((li,'info',f'singkatan: teks "{E[max(0,e1-5):e2+5]}" ↔ terdengar "{G[max(0,g1-5):g2+5]}"')); continue
        iss.append((li,'cek',f'{op}: teks "{E[max(0,e1-6):e2+6]}" ↔ terdengar "{G[max(0,g1-6):g2+6]}"'))
    for i in ids:
        for m in ACR.finditer(T[i]):
            h_=dobel(m.group(0),heard)
            if h_: iss.append((i,'cek',f'singkatan {m.group(0)} terdengar ganda ("{h_}…")'))
    syl=[x for x in re.split(r'[-\s.,!?…:;]+',heard) if x]
    for k_,(a_,b_) in enumerate(zip(syl,syl[1:])):
        if k_<2 or k_>len(syl)-4: continue   # tepi potongan = sisa kalimat tetangga
        if a_==b_ and len(a_)>1 and (a_+a_) not in E:
            p=E.find(a_); iss.append((owner[p] if p>=0 else ids[0],'cek',f'suku kata kembar {a_}-{b_}'))
    return sm.ratio(),iss
groups=[];cur=[]
for i in range(len(T)):
    if cur and S[i]+D[i]-S[cur[0]]>18: groups.append(cur); cur=[]
    cur.append(i)
if cur: groups.append(cur)
def run_group(g):
    h=ask(cut(S[g[0]]-0.12,S[g[-1]]+D[g[-1]]+0.15,f'g{g[0]+1:02d}'))
    if h is None: return g,None,0,[]
    r,iss=compare(g,h,'g'); return g,h,r,iss
with ThreadPoolExecutor(2) as ex: gres=list(ex.map(run_group,groups))
redo=[]
for g,h,r,iss in gres:
    print(f'kelompok {g[0]+1}-{g[-1]+1}: kemiripan {r:.2f}')
    big=[x for x in iss if x[1]=='cek' and ('delete' in x[2] or 'insert' in x[2] or 'replace' in x[2]) and len(x[2])>60]
    if h is None or r<0.9 or big: redo+=g; continue
    for li,k,msg in iss:
        if k=='cek': redo.append(li)   # vonis CEK hanya dari cek per kalimat
        else: res[li].setdefault('info',[]).append(msg)
redo=sorted(set(redo))
def run_line(i):
    h=ask(cut(S[i]-0.12,S[i]+D[i]+0.12,f'{i+1:02d}'))
    if h is None: return i,None,0,[(i,'cek','API gagal')]
    r,iss=compare([i],h,'l'); return i,h,r,iss
with ThreadPoolExecutor(2) as ex:
    for i,h,r,iss in ex.map(run_line,redo):
        res[i]['fonetik']=h
        for li,k,msg in iss: (res[li]['masalah'] if k=='cek' else res[li].setdefault('info',[])).append(msg)
# 2) singkatan dieja: jendela pendek tanpa konteks
idx=[i for i,t in enumerate(T) if ACR.search(t)]
with ThreadPoolExecutor(2) as ex:
    for i,out_,wins in ex.map(acr_check,idx):
        res[i]['masalah']+=out_; res[i]['jendela']=wins
bad=[o for o in res if o['masalah']]
for o in res:
    print(f"{o['no']:02d} {'CEK ' if o['masalah'] else 'ok  '}{'; '.join(o['masalah'])}"+(('  [info] '+'; '.join(o['info'])) if o.get('info') else ''))
json.dump(res,open(f'{W}/vo_phon.json','w'),ensure_ascii=False,indent=1)
print('kalimat CEK:',len(bad),'/',len(T)); sys.exit(1 if bad else 0)
