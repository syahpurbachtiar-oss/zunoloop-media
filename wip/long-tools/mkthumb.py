"""Thumbnail YouTube 1280x720 dari frame markas tanpa FX + teks besar.
Pakai: python3 mkthumb.py HUBDIR LINE FRAC OUT.png "BARIS1" "BARIS2" "LENCANA"
"""
import json, os, re, shutil, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H, line, frac, OUT, t1, t2, badge = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4], sys.argv[5], sys.argv[6], sys.argv[7]
T = "/tmp/thumbw"; shutil.rmtree(T, ignore_errors=True); os.makedirs(T)
for f in ["head.html", "helpers.js", "data.json", "mix.wav"]:
    if os.path.exists(f"{H}/{f}"): shutil.copy(f"{H}/{f}", T)
for l in ["kit", "node_modules", "mp3"]: os.symlink(os.path.realpath(f"{H}/{l}"), f"{T}/{l}")
m = open(f"{H}/main.js").read()
K = int(os.environ.get("TH_K", "-1")); OFF = os.environ.get("TH_OFF", "-.55,.3,.9"); LR = os.environ.get("TH_LR", ".55")
if K >= 0:
    a0 = "let [pos,tg,fov]=sh_.cam(u,T);"; assert a0 in m
    m = m.replace(a0, a0 + f"{{const h_=headW(),q_=tgtM({K});tg=q_.clone().lerp(h_,{LR});pos=q_.clone().add(Cm({OFF}));fov=40}}")
m = m.replace("FX.stage(", "(()=>0)(").replace("FX.karaoke(", "(()=>0)(").replace("if(sh_.fx)sh_.fx(", "if(0)sh_.fx(")
open(f"{T}/main.js", "w").write(m); open(f"{T}/scene.html", "w").write(open(f"{T}/head.html").read() + open(f"{T}/helpers.js").read() + m)
d = json.load(open(f"{T}/data.json")); t = d["starts"][line] + d["durs"][line] * frac
subprocess.run(["python3", "pipeline/render.py", T, "shot", f"{t:.2f}"], cwd="/home/claude/zunoloop-media", env={**os.environ, "ZL_LAND": "1"}, check=True, capture_output=True)
im = Image.open(f"{T}/preview/s0.png").convert("RGB").resize((1280, 720), Image.LANCZOS)
F = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
dr = ImageDraw.Draw(im)
def txt(s, y, size, fill):
    f = ImageFont.truetype(F, size); x = 40
    dr.text((x, y), s, font=f, fill=fill, stroke_width=max(6, size // 11), stroke_fill=(10, 12, 20))
    return f.getbbox(s)[3] + y
y = txt(t1, 18, 88, (255, 255, 255)); y = txt(t2, y + 4, 104, (255, 214, 0))
f = ImageFont.truetype(F, 50); w = f.getbbox(badge)[2] + 44
bx, by = 1280 - w - 32, 720 - 96
dr.rounded_rectangle([bx, by, bx + w, by + 70], 16, fill=(232, 48, 48), outline=(255, 255, 255), width=4)
dr.text((bx + 22, by + 4), badge, font=f, fill=(255, 255, 255))
im.save(OUT); im.save(OUT.replace(".png", ".jpg"), quality=92); print(OUT, f"t={t:.2f}")
