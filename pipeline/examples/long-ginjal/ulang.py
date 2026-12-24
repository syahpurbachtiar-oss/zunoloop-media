import json,os,sys
sys.argv=['x','none'];exec(open('r2.py').read().split("M=sys.argv[1]")[0])
sh=json.load(open('tokoh.json'));F=sorted({i for a,b,*_ in sh for i in range(int(a*30+.999),min(15783,int(b*30+.999)))})
if not os.path.exists('ulang.tanda'):
    for i in F:
        p=f'frames/{i:05d}.jpg'
        if os.path.exists(p):os.remove(p)
    open('ulang.tanda','w').write('x')
J=[(i,i/30) for i in range(15783) if not os.path.exists(f'frames/{i:05d}.jpg')];print(len(F),len(J),flush=True)
build('sc_ulang.html')
def cb(i,d):
    open(f'frames/{i:05d}.t','wb').write(d);os.replace(f'frames/{i:05d}.t',f'frames/{i:05d}.jpg')
asyncio.run(run(J,'sc_ulang.html',cb));print('selesai')
