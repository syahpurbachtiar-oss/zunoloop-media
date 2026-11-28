"""Rakit video panjang 16:9 dari potongan [(file, mulai, akhir)] → OUT.
Pakai: python3 assemble.py OUT spec.json   spec = [["path.mp4", t0, t1|null], ...]
Tiap potongan: fade audio 0,12 s di awal & akhir (tanpa klik), video dipotong tepat (re-encode), lalu disambung."""
import json, subprocess, sys
out, spec = sys.argv[1], json.load(open(sys.argv[2]))
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
inp, fc, cat = [], [], ""
for i, (f, a, b) in enumerate(spec):
    b = dur(f) if b is None else b; d = b - a
    inp += ["-i", f]
    fc.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[v{i}]")
    fc.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.12,afade=t=out:st={max(0,d-0.12):.3f}:d=0.12[a{i}]")
    cat += f"[v{i}][a{i}]"
fc.append(f"{cat}concat=n={len(spec)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-profile:v", "high", "-g", "60", "-movflags", "+faststart",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", out], check=True)
print(out, round(dur(out), 2))
