"""Bangun ulang workdir Short (9:16) dari pipeline/examples/<slug> (versi yang tayang).
Pakai: python3 mkseg.py SLUG DST [WORKDIR_LAMA_berisi_mp3]
- scene.html dipecah di 'const SH=[]' → head.html + helpers.js (kosong) + main.js
- data.json disalin; mp3/ disalin dari workdir lama bila jumlahnya cocok (kalau tidak: perlu suara baru)
"""
import json, os, shutil, sys
slug, D = sys.argv[1], os.path.abspath(sys.argv[2]); old = sys.argv[3] if len(sys.argv) > 3 else None
E = f"/home/claude/zunoloop-media/pipeline/examples/{slug}"
os.makedirs(D, exist_ok=True)
s = open(f"{E}/scene.html").read()
k = s.index("const SH=[]")
open(f"{D}/head.html", "w").write(s[:k]); open(f"{D}/helpers.js", "w").write(""); open(f"{D}/main.js", "w").write(s[k:])
shutil.copy(f"{E}/data.json", f"{D}/data.json")
for f in ["research.md", "shots.md"]:
    if os.path.exists(f"{E}/{f}"): shutil.copy(f"{E}/{f}", f"{D}/{f}")
for l in ["node_modules", "kit"]:
    p = f"{D}/{l}"
    if not os.path.lexists(p): os.symlink(os.path.realpath(f"/home/claude/zl/bact/{l}"), p)
n = len(json.load(open(f"{D}/data.json"))["lines"])
if old and os.path.isdir(f"{old}/mp3") and all(os.path.exists(f"{old}/mp3/{i:02d}.mp3") for i in range(1, n + 1)):
    os.makedirs(f"{D}/mp3", exist_ok=True)
    for i in range(1, n + 1): shutil.copy(f"{old}/mp3/{i:02d}.mp3", f"{D}/mp3/{i:02d}.mp3")
    print(slug, n, "kalimat, mp3 lama disalin")
else:
    print(slug, n, "kalimat, PERLU SUARA BARU")
