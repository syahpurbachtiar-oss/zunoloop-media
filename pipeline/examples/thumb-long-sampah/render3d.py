import asyncio,sys,http.server,threading,functools,os
W=os.path.abspath(sys.argv[1]);code=open(sys.argv[2]).read();out=sys.argv[3]
h=functools.partial(http.server.SimpleHTTPRequestHandler,directory=W);h.log_message=lambda *a,**k:None
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),h);threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]);pg=await b.new_page(viewport={"width":1280,"height":720})
        pg.on("pageerror",lambda e:print("PAGEERR",str(e)[:600]));pg.on("console",lambda m:print("CONSOLE",m.text[:300]) if m.type=='error' else None)
        await pg.goto(f"http://127.0.0.1:{s.server_address[1]}/scene.html?capture=1")
        await pg.wait_for_function("window.__ready===1",timeout=90000)
        await pg.evaluate("document.querySelectorAll('canvas').forEach((c,i)=>{if(c.id!=='c')c.style.visibility='hidden'})")
        r=await pg.evaluate("c=>{try{window.__thumb(c);return 'ok'}catch(e){return 'ERR '+e.stack}}",code);print(r)
        await (await pg.query_selector('#c')).screenshot(path=out)
        await b.close()
asyncio.run(main())
