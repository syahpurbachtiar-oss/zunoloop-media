import asyncio,sys,functools,http.server,threading,os,json
from playwright.async_api import async_playwright
from PIL import Image
ARGS=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--hide-scrollbars"]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
    V=json.loads(sys.argv[1]);out=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);pg=await b.new_page(viewport={"width":1080,"height":1920})
        pg.on("pageerror",lambda e:(print("ERR",(str(e)+"\n"+str(getattr(e,"stack","")))[:900],flush=True),os._exit(3)));pg.on("console",lambda c:print("LOG",c.text[:400]) if 'GPU stall' not in c.text else None)
        await pg.goto(f"http://127.0.0.1:{s.server_address[1]}/uji.html");await pg.wait_for_function("window.__ready===1",timeout=300000)
        for i,o in enumerate(V):
            r=await pg.evaluate("o=>window.__view(o)",o);print(i,r);await pg.screenshot(path=f"/tmp/u{i}.png");out.append(f"/tmp/u{i}.png")
        await b.close()
    im=[Image.open(f).convert('RGB').crop((0,420,1080,1500)).resize((720,720)) for f in out];n=min(3,len(im));I=Image.new('RGB',(720*n,720*((len(im)+n-1)//n)))
    for i,x in enumerate(im):I.paste(x,(720*(i%n),720*(i//n)))
    I.save('/tmp/uj.jpg',quality=90)
asyncio.run(main())
