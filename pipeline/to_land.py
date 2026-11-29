"""Salin workdir Short (9:16) → segmen video panjang (16:9).
Pakai: python3 to_land.py SRC DST
- head.html: kanvas 1920x1080
- data.json: buang kalimat 'Selamat…' & 'Follow…' (akhir Short)
- main.js: buang shot kalimat yang dibuang; fov dikali FOVK (layar lebar); aturan kY potret dimatikan
"""
import json, os, re, shutil, sys
S, D = map(os.path.abspath, sys.argv[1:3]); os.makedirs(D, exist_ok=True)
for f in ["head.html", "helpers.js", "main.js", "data.json", "research.md", "shots.md", "cover.html"]:
    if os.path.exists(f"{S}/{f}"): shutil.copy(f"{S}/{f}", f"{D}/{f}")
for l in ["node_modules", "kit"]:
    p = f"{D}/{l}"
    if not os.path.lexists(p): os.symlink(os.path.realpath(f"{S}/{l}"), p)
d = json.load(open(f"{D}/data.json")); L = d["lines"]
drop = [i for i, l in enumerate(L) if re.match(r"\s*(Selamat|Follow)", l)]
assert drop and drop == list(range(len(L) - len(drop), len(L))), drop
n = len(L) - len(drop)
for k in ["lines", "tts", "chips", "problems", "stageKeys", "keys"]:
    if k in d: d[k] = d[k][:n]
json.dump(d, open(f"{D}/data.json", "w"), ensure_ascii=False, indent=1)
os.makedirs(f"{D}/mp3", exist_ok=True)
for i in range(1, n + 1): shutil.copy(f"{S}/mp3/{i:02d}.mp3", f"{D}/mp3/{i:02d}.mp3")
h = open(f"{D}/head.html").read()
h = h.replace("width:1080px;height:1920px", "width:1920px;height:1080px").replace('width="1080" height="1920"', 'width="1920" height="1080"').replace("const W=1080,H=1920", "const W=1920,H=1080")
assert "1920px;height:1080px" in h and "const W=1920,H=1080" in h
open(f"{D}/head.html", "w").write(h)
m = open(f"{D}/main.js").read()
out = []
for ln in m.split("\n"):
    mm = re.match(r"\s*S\((\d+),", ln)
    if mm and int(mm.group(1)) >= n: continue
    out.append(ln)
m = "\n".join(out)
c = len(re.findall(r"cam\.fov=fov\|\|40;", m)); assert c == 1, c
m = m.replace("cam.fov=fov||40;", "cam.fov=(fov||40)*FOVK;")
m = m.replace("\nfunction render(", "\nconst FOVK=.72;/* 16:9: fov potret dipersempit supaya subjek tetap besar */\nfunction render(", 1)
assert "const FOVK" in m
m, k = re.subn(r"if\((?:!sh\.noKY&&\()?top>680\|\|\(bot>1150&&top<1550\)\)\)?kY=560", "/*16:9: subtitle tetap di bawah*/void top,bot", m)
print("drop", drop, "n", n, "kY", k)
open(f"{D}/main.js", "w").write(m)
