import asyncio,sys,functools,http.server,threading,os,json
from playwright.async_api import async_playwright
ARGS=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--hide-scrollbars"]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);pg=await b.new_page(viewport={"width":1080,"height":1920})
        pg.on("pageerror",lambda e:print("ERR",str(e)[:500]))
        await pg.goto(f"http://127.0.0.1:{s.server_address[1]}/scene.html");await pg.wait_for_function("window.__ready===1",timeout=300000)
        for i,(k,f,js) in enumerate(json.load(open(sys.argv[1]))):
            r=await pg.evaluate("([k,f,js])=>{const T=window.__T,s=window.__SH[k],t=s[0]+(s[1]-s[0])*f;window.__render(t);const o=new Function('T','t','k',js)(T,t,k);window.__render(t);return o===undefined?null:o}",[k,f,js]);print(i,json.dumps(r)[:1500] if r is not None else '');await pg.screenshot(path=f"/tmp/p{i}.png")
        await b.close()
asyncio.run(main())
