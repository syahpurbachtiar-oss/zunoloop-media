import asyncio,sys,functools,http.server,threading,os
sys.path.insert(0,'/home/claude/zunoloop-media/pipeline')
from playwright.async_api import async_playwright
from PIL import Image
ARGS=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--hide-scrollbars"]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);pg=await b.new_page(viewport={"width":1080,"height":1920})
        pg.on("pageerror",lambda e:(print("ERR",(str(e)+"\n"+str(getattr(e,"stack","")))[:900],flush=True),os._exit(3)));pg.on("console",lambda c:print("LOG",c.text[:300]) if 'GPU stall' not in c.text else None)
        await pg.goto(f"http://127.0.0.1:{s.server_address[1]}/scene.html")
        await pg.wait_for_function("window.__ready===1",timeout=300000)
        SH=await pg.evaluate("window.__SH")
        a=sys.argv[1]; fr=[float(x) for x in (sys.argv[2] if len(sys.argv)>2 else '.6').split(',')]
        ks=range(len(SH)) if a=='all' else [int(x) for x in a.split(',')]
        out=[]
        for k in ks:
            t0,t1=SH[k][:2]
            for f in fr:
                t=t0+(t1-t0)*f; v=await pg.evaluate("t=>{window.__render(t);return window.__fxViol||[]}",t)
                fn=f"preview/k{k:02d}_{int(f*100):02d}.png";await pg.screenshot(path=fn);out.append(fn)
                if v:print(k,'K%d'%(SH[k][2]+1),round(t,2),v)
        await b.close()
        w,h=(360,640) if len(out)>4 else (540,960);n=min(6,len(out)) if len(out)>4 else len(out)
        for pgn in range(0,len(out),12):
            q=out[pgn:pgn+12];im=Image.new('RGB',(w*n,h*((len(q)+n-1)//n)))
            for i,f in enumerate(q): im.paste(Image.open(f).convert('RGB').resize((w,h)),(w*(i%n),h*(i//n)))
            im.save(f'preview/lbr{pgn//12}.jpg',quality=88)
asyncio.run(main())
