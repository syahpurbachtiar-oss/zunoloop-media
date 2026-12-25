import sys,asyncio,io,numpy as np
sys.argv=['x','none'];exec(open('r2.py').read().split("M=sys.argv[1]")[0])
build('sc_pv.html');S=json.load(open('ev.json'))[1]+[__import__('json').load(open('data.json'))['total']]
T=[(a+b)/2 for a,b in zip(S,S[1:])][int(__import__("os").environ.get("G","0"))::2];R1={};R2={}
mkc=lambda R:(lambda i,b:R.__setitem__(i,np.asarray(Image.open(io.BytesIO(b)),np.int16)))
asyncio.run(run(list(enumerate(T)),'sc_pv.html',mkc(R1),1))
J=list(enumerate(T))[::-1];asyncio.run(run(J,'sc_pv.html',mkc(R2),1))
bad=[(round(t,2),round(float(np.abs(R1[i]-R2[i]).max()),1),round(float(np.abs(R1[i]-R2[i]).mean()),4)) for i,t in enumerate(T) if np.abs(R1[i]-R2[i]).max()>8]
print(len(T),'beda',bad)
