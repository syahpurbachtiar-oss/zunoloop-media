"""Bangun markas (hub) video panjang dari template long/hub/main.js + konfigurasi tema.
Pakai: python3 mkhub.py TEMA DST   (TEMA = modul python di exp/hub_<TEMA>.py berisi TITLE, N, MAQ, QZ, LINES, TTS, CHIPS, KEYS, SH0, SPK, SUB, END)
"""
import importlib.util, json, os, sys
tema, D = sys.argv[1], sys.argv[2]
sp = importlib.util.spec_from_file_location("t", f"/home/claude/zl/exp/hub_{tema}.py"); T = importlib.util.module_from_spec(sp); sp.loader.exec_module(T)
src = open("/home/claude/zl/long/hub/main.js").read().split("\n")
def find(prefix):
    for i, l in enumerate(src):
        if l.startswith(prefix): return i
    raise KeyError(prefix)
a = find("// 8 alas maket bernomor"); b = find("// maskot di ujung kanan meja")
c = find("const sweep="); q = find("const QZ="); s0 = find("// K0 cuplikan"); s1 = find("SHL.sort(")
N = T.N
maq = [f"// {N} alas maket bernomor",
       f"const MX=i=>{-(N-1)/2*T.GAP:.3f}+i*{T.GAP};const PEDS=[];",
       src[a + 2],
       src[a + 3].replace("for(let i=0;i<8;i++)", f"for(let i=0;i<{N};i++)"),
       src[a + 4], src[a + 5], src[a + 6], T.MAQ]
assert "for(let i=0;i<" in maq[3]
sweep = f"const sweep=(u,T)=>{{const f=cl(u/(T*.85),0,1);const a=tgtM(0),b=tgtM({N-1});pointArm(a.clone().lerp(b,e3(f)),u)}};"
qz = "const QZ=" + json.dumps(T.QZ, ensure_ascii=False) + ";"
shots = T.SHOTS
out = src[:a] + maq + src[b:c] + [sweep] + src[c + 1:q] + [qz] + src[q + 1:s0] + [shots] + src[s1:]
m = "\n".join(out)
m = m.replace(src[1], f"/* ================= MARKAS ZUNOLOOP (16:9): meja {N} maket \"{T.TITLE}\" ================= */")
# animasi khusus tema lama (bakteri maket 7) dibuang; diganti ANIM tema
import re
m, k = re.subn(r"\n // bakteri berkerumun[^\n]*\n const c7=[^\n]*\n", "\n" + T.ANIM + "\n", m); assert k == 1, k
m = m.replace("const camA=()=>[Cm(.5,1.9,6.2),Cm(.5,1.05,-.3),46];", "const camA=()=>[Cm(.5,1.85,5.1),Cm(.5,1.05,-.3),52];/* kamera tetap di dalam ruangan (dinding depan z=5,5) */"); assert "Cm(.5,1.85,5.1)" in m
os.makedirs(D, exist_ok=True); open(f"{D}/main.js", "w").write(m)
n = len(T.LINES)
d = {"slug": T.SLUG, "hook": T.HOOK, "lines": T.LINES, "tts": T.TTS, "chips": T.CHIPS, "problems": [""] * n, "stageKeys": ["*"] * n, "keys": T.KEYS}
assert all(len(d[x]) == n for x in ["tts", "chips", "keys"])
p = f"{D}/data.json"
if os.path.exists(p):
    old = json.load(open(p))
    for x in ["starts", "durs", "total"]:
        if x in old and old.get("lines") == T.LINES: d[x] = old[x]
json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
print("hub", tema, N, "maket", n, "kalimat")
