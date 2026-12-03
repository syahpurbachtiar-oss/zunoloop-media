"""Susun spec.json + chapters untuk assemble_long.py.
Pakai: python3 mkspec.py TEMA HUBDIR OUTDIR SEG1 SEG2 ...   (TEMA → exp/hub_<TEMA>.py: CUTS, CHAPTERS)
Hub dipotong tepat di awal kalimat CUTS[k] (jawaban bab k) → segmen bab k disisipkan sebelum potongan itu."""
import importlib.util, json, subprocess, sys, os
tema, H, OUT, *SEGS = sys.argv[1:]
sp = importlib.util.spec_from_file_location("t", f"/home/claude/zl/exp/hub_{tema}.py"); T = importlib.util.module_from_spec(sp); sp.loader.exec_module(T)
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
d = json.load(open(f"{H}/data.json")); assert not d.get("_placeholder"), "hub masih timing sementara"
assert len(SEGS) == len(T.CUTS)
cuts = [round(d["starts"][c] - .03, 3) for c in T.CUTS]
spec, t, chap = [], 0.0, []
prev = 0.0
for k, (c, s) in enumerate(zip(cuts, SEGS)):
    spec.append([f"{H}/out.mp4", prev, c]); t += c - prev
    chap.append((t, T.CHAPTERS[k + 1])); spec.append([f"{s}/out.mp4", 0, None]); t += dur(f"{s}/out.mp4"); prev = c
spec.append([f"{H}/out.mp4", prev, None]); chap.append((t, T.CHAPTERS[-1]))
os.makedirs(OUT, exist_ok=True); json.dump(spec, open(f"{OUT}/spec.json", "w"), indent=0)
fmt = lambda x: f"{int(x // 60)}:{int(x % 60):02d}"
lines = [f"0:00 {T.CHAPTERS[0]}"] + [f"{fmt(a)} {b}" for a, b in chap]
open(f"{OUT}/chapters.txt", "w").write("\n".join(lines) + "\n"); print("\n".join(lines))
