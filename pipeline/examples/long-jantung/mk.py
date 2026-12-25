import re,json,os
sec=[]
for p in re.split(r'^## ',open('naskah.md').read(),flags=re.M)[1:]:
    h,b=p.split('\n',1);sec.append((h,[x.strip() for x in b.split('\n\n') if x.strip()]))
R=[('BPJS','be-pe-je-es'),('IGD','i-ge-de'),('WHO','we-ha-o'),('ILO','i-el-o'),('Munich','Myunik'),('koroner','koroner'),('Puskesmas','puskesmas')]
def T(s):
    for a,b in R:s=s.replace(a,b)
    return s
G={'A':[0,1],'B':[2,3],'C':[4,5],'D':[6,7],'E':[8,9]}
for g,ix in G.items():
    L=[l for i in ix for l in sec[i][1]];os.makedirs(f'{g}/mp3',exist_ok=True);os.makedirs(f'{g}/seg',exist_ok=True)
    json.dump({'lines':L,'tts':[T(l) for l in L],'sec':[sec[i][0] for i in ix for _ in sec[i][1]]},open(f'{g}/data.json','w'),ensure_ascii=False,indent=1);print(g,len(L),sum(len(l.split()) for l in L))
