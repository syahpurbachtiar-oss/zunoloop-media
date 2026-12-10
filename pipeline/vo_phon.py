"""Audit ucapan per kalimat (R35): transkripsi FONETIK Gemini, bukan transkripsi biasa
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
key=os.environ['GEMINI_API_KEY']; M=os.environ.get('VO_MODEL','gemini-3.5-flash')
d=json.load(open(f'{W}/data.json')); T=d['tts']; S=d['starts']; D=d['durs']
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
    for k in range(8):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(
              f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent",data=json.dumps(body).encode(),
              headers={"Content-Type":"application/json","x-goog-api-key":key}),timeout=180))
            return r['candidates'][0]['content']['parts'][-1]['text'].strip().lower()
        except Exception as e:
            time.sleep(8*(k+1))
    return None
def kembar(trans,exp):
    syl=[x for x in re.split(r'[-\s.,!?…:;]+',trans) if x]
    return sorted({a+'-'+b for a,b in zip(syl,syl[1:]) if a==b and len(a)>1 and (a+a) not in let(exp)})
def vowels(s): return len(re.findall(r'[aiueo]+',s.lower()))
def line(i):
    a,dur=S[i],D[i]; exp=T[i]; res={'no':i+1,'tts':exp,'masalah':[]}
    t=ask(cut(a-0.12,a+dur+0.12,f'{i+1:02d}'))
    res['fonetik']=t
    if t is None: res['masalah'].append('API gagal'); return res
    r=difflib.SequenceMatcher(None,let(t),let(exp)).ratio(); res['mirip']=round(r,2)
    if r<0.80: res['masalah'].append(f'beda teks {r:.2f}')
    k=kembar(t,exp)
    if k: res['masalah'].append('suku kata kembar '+','.join(k))
    for m in ACR.finditer(exp):
        acr=m.group(0); pre=exp[:m.start()]
        tot=max(1,vowels(exp)); f0=vowels(pre)/tot; f1=(vowels(pre)+vowels(acr))/tot
        t0=a+dur*f0; t1=a+dur*f1
        for off in (-0.35,0.35):
            w=ask(cut(t0-0.5+off,t1+0.5+off,f'{i+1:02d}_acr{off:+.2f}'))
            res.setdefault('jendela',[]).append(w)
            if w is None: continue
            syl=[x for x in re.split(r'[-\s.,!?…:;]+',w) if x]
            al={x.lower() for x in acr.split('-')}
            dob=[a_ for a_,b_ in zip(syl,syl[1:]) if a_==b_ and a_ in al]
            if dob: res['masalah'].append(f'singkatan {acr}: terdengar ganda "{dob[0]}-{dob[0]}" (jendela {off:+.2f})')
    return res
with ThreadPoolExecutor(3) as ex: out=list(ex.map(line,range(len(T))))
bad=[o for o in out if o['masalah']]
for o in out:
    print(f"{o['no']:02d} {'CEK ' if o['masalah'] else 'ok  '}{o.get('mirip','')} {'; '.join(o['masalah'])}")
    if o['masalah']: print('    exp:',o['tts'][:110]); print('    got:',(o.get('fonetik') or '')[:140])
json.dump(out,open(f'{W}/vo_phon.json','w'),ensure_ascii=False,indent=1)
print('kalimat CEK:',len(bad),'/',len(T)); sys.exit(1 if bad else 0)
