import asyncio,sys,functools,http.server,threading,os
from playwright.async_api import async_playwright
ARGS=["--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--hide-scrollbars"]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(("127.0.0.1",0),functools.partial(H,directory=os.getcwd()));threading.Thread(target=s.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=ARGS);pg=await b.new_page(viewport={"width":1080,"height":1920});await pg.goto(f"http://127.0.0.1:{s.server_address[1]}/scene.html");await pg.wait_for_function("window.__ready===1",timeout=300000)
        print(await pg.evaluate("""([k,f,x,y])=>{const T=window.__T,s=window.__SH[k];T.render(s[0]+(s[1]-s[0])*f);const r=new T.THREE.Raycaster();r.setFromCamera(new T.THREE.Vector2(x*2-1,1-y*2),T.cam);return r.intersectObject(T.SETS[s[3]],true).slice(0,6).map(h=>[h.distance/T.U,h.object.geometry.type,h.object.type,h.object.material.color&&h.object.material.color.getHexString(),h.object.visible,h.point.toArray().map(v=>v/T.U)])}""",[int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4])]));await b.close()
asyncio.run(main())
