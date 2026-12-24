import re,json,os
sec=[]
for f in 'abc':
    for p in re.split(r'^## ',open(f+'.md').read(),flags=re.M)[1:]:
        h,b=p.split('\n',1); v=b.split('**Gambar:**')[0].strip()
        v=v.replace('Pipa kecilnya menebal, menyempit, dan','Pipa kecilnya rusak, menyempit, dan')
        sec.append((h,[x.strip() for x in v.split('\n\n') if x.strip()]))
R=[('laundry-nya','londri-nya'),('Laundry','Londri'),('laundry','londri'),('THR','te-ha-er'),('BPOM','be-pe-o-em'),('BPJS','be-pe-je-es'),('IGD','i-ge-de'),('University College London','Yuniversiti Kolej London'),('Brussels','Brasels'),('rabdomiolisis','rabdo-miolisis'),('aristolokat','aristo-lokat'),('cola','kola'),('gym','jim'),('Mars','Mars'),('ibuprofen','ibu-profen'),('cespleng','cès-pleng'.replace('è','e')),('Kemenkes','Kemen-kes'),('"','')]
def T(s):
    for a,b in R: s=s.replace(a,b)
    return s
G={'A':[0,1],'B':[2],'C':[3,4],'D':[5,6],'E':[7,8],'F':[9]}
for g,ix in G.items():
    L=[l for i in ix for l in sec[i][1]]
    # gabungkan baris sangat pendek supaya pemotongan stabil
    os.makedirs(f'{g}/mp3',exist_ok=True)
    json.dump({'lines':L,'tts':[T(l) for l in L],'sec':[sec[i][0] for i in ix for _ in sec[i][1]]},open(f'{g}/data.json','w'),ensure_ascii=False,indent=1)
    print(g,len(L),'baris',sum(len(l.split()) for l in L),'kata')
