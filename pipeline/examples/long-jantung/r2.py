"""r2.py shot "t t t" out.png cols | r2.py rng a b (detik) | r2.py info"""
import asyncio,sys,os,base64,io,json,threading,http.server,functools
from PIL import Image
W=os.path.dirname(os.path.abspath(__file__));os.chdir(W);FPS=30
SEED="(()=>{let a=0x2545F491;Math.random=function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}})()"
ARGS=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--hide-scrollbars"]
def build(name):
    fs=['1head.js','2kit.js','3sets.js','4open.js','5eng.js']+sorted(f for f in os.listdir('.') if f.startswith('p') and f.endswith('.js'))+['9tail.js']
    open(name,'w').write('\n'.join(open(f).read() for f in fs))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=W));threading.Thread(target=s.serve_forever,daemon=True).start();return s.server_address[1]
async def page(p,port,name):
    b=await p.chromium.launch(args=ARGS);pg=await b.new_page(viewport={'width':1920,'height':1080});await pg.add_init_script(SEED)
    pg.on('pageerror',lambda e:print('ERR',str(e)[:500],flush=True));pg.on('console',lambda m:print('CON',m.text[:200],flush=True) if m.type=='error' and 'favicon' not in m.text and '404' not in m.text else None)
    await pg.goto(f'http://127.0.0.1:{port}/{name}');await pg.wait_for_function('window.__ready===1',timeout=120000);return b,pg
async def run(jobs,name,cb,nw=2):
    from playwright.async_api import async_playwright
    port=serve()
    async with async_playwright() as p:
        async def w(js):
            b,pg=await page(p,port,name)
            for k,t in js:
                try:cb(k,base64.b64decode(await pg.evaluate('t=>window.__jpg(t)',t)))
                except Exception as e:print('GAGAL',k,t,str(e)[:260],flush=True)
            await b.close()
        await asyncio.gather(*[w(jobs[i::nw]) for i in range(nw) if jobs[i::nw]])
M=sys.argv[1]
if M=='shot':
    build('sc_pv.html');ts=[float(x) for x in sys.argv[2].split()];c=int(sys.argv[4]) if len(sys.argv)>4 else 3;w,h=(640,360) if c>2 else (960,540);n=len(ts);O=Image.new('RGB',(w*min(c,n),h*((n+c-1)//c)))
    def cb(i,b):O.paste(Image.open(io.BytesIO(b)).resize((w,h),Image.LANCZOS),(w*(i%c),h*(i//c)))
    asyncio.run(run(list(enumerate(ts)),'sc_pv.html',cb));O.save(sys.argv[3])
elif M=='cov':
    build('sc_pv.html')
    async def go():
        from playwright.async_api import async_playwright
        async with async_playwright() as p:
            b,pg=await page(p,serve(),'sc_pv.html');open('cover.png','wb').write(base64.b64decode(await pg.evaluate('window.__cov()')));await b.close()
    asyncio.run(go())
elif M=='info':
    build('sc_pv.html')
    async def go():
        from playwright.async_api import async_playwright
        async with async_playwright() as p:
            b,pg=await page(p,serve(),'sc_pv.html');print('celah',await pg.evaluate('window.__gap'));print(len(await pg.evaluate('window.__SH')),'shot');json.dump(await pg.evaluate('window.__ev()'),open('ev.json','w'));await b.close()
    asyncio.run(go())
else:
    a,b=float(sys.argv[2]),float(sys.argv[3]);nm=f'sc_{int(a*10)}.html';build(nm);f0,f1=round(a*FPS),round(b*FPS);js=[(i,i/FPS) for i in range(f0,f1) if not os.path.exists(f'frames/{i:05d}.jpg')]
    def cb(i,d):
        open(f'frames/{i:05d}.t','wb').write(d);os.replace(f'frames/{i:05d}.t',f'frames/{i:05d}.jpg')
    asyncio.run(run(js,nm,cb));print('selesai',f0,f1,len(js))
