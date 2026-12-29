"""Motion blur untuk shot yang dunianya melaju cepat (kereta, mobil, pesawat): tiap frame = rata-rata N render dengan
window.__dt digeser di dalam bukaan rana 180° (0,5 frame). Scene harus memakai (window.__dt||0) di gerak dunianya.
Pakai: python3 -I blur.py WORKDIR 0,24,37 [N=4]     (nomor shot; menimpa frames/%05d.png shot itu; lalu jalankan render.py full
untuk menyatukan ulang videonya — frame yang sudah ada tidak dirender lagi)"""
import asyncio, http.server, io, math, os, re, sys, threading
import numpy as np
from PIL import Image
W = os.path.abspath(sys.argv[1]); SHOTS = [int(x) for x in sys.argv[2].split(",")]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 4
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "render.py")).read(); SEED = re.search(r'^SEED_JS\s*=\s*(.+?)(?:\s+#.*)?$', src, re.M).group(1); SEED_JS = eval(SEED)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=W, **k)
    def log_message(s, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
ARGS = ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--hide-scrollbars"]
async def worker(p, k, n):
    b = await p.chromium.launch(args=ARGS); pg = await b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1); await pg.add_init_script(SEED_JS)
    await pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/scene.html?capture=1"); await pg.wait_for_function("window.__ready===1", timeout=400000)
    sh = await pg.evaluate("window.__SH"); fr = []
    for s in SHOTS: fr += [f for f in range(math.ceil(sh[s][0] * 30 - 1e-6), math.ceil(sh[s][1] * 30 - 1e-6)) if os.path.exists(f"{W}/frames") and f < math.ceil(sh[-1][1] * 30 - 1e-6)]
    for f in fr[k::n]:
        out = f"{W}/frames/{f:05d}.png"; ac = None
        if os.path.exists(f"{W}/frames/.blur{f:05d}"): continue
        for i in range(N):
            await pg.evaluate("([t,d])=>{window.__dt=d;window.__render(t)}", [f / 30, ((i + .5) / N - .5) * .5 / 30])
            a = np.asarray(Image.open(io.BytesIO(await pg.screenshot())).convert("RGB"), np.float32); ac = a if ac is None else ac + a
        Image.fromarray(np.uint8(np.round(ac / N))).save(out + ".tmp.png"); os.replace(out + ".tmp.png", out); open(f"{W}/frames/.blur{f:05d}", "w").close()
    await b.close(); print("worker", k, len(fr[k::n]), "frame")
async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p: await asyncio.gather(*[worker(p, k, 2) for k in range(2)])
asyncio.run(main())
