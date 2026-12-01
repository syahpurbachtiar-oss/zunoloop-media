"""R34: susun ulang narasi dari mp3/NN.mp3 TANPA mengubah timing video: tiap kalimat dirata-volume (vo_norm) lalu
di-atempo agar durasinya sama persis dengan durs[i] lama di data.json; ditaruh di starts[i]; lalu mix ulang dengan music.wav.
Pakai: python3 remix_vo.py WORKDIR   → WORKDIR/vo.wav + mix.wav baru (starts/durs/total TIDAK berubah)"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import vo_norm
W = sys.argv[1]; d = json.load(open(f"{W}/data.json")); n = len(d["lines"])
run = lambda *a: subprocess.run(a, check=True)
dur = lambda f: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
os.makedirs(f"{W}/trim", exist_ok=True); os.makedirs(f"{W}/sp", exist_ok=True); files = []
for i in range(1, n + 1):
    t = f"{W}/trim/{i:02d}.wav"
    run("ffmpeg", "-v", "error", "-y", "-i", f"{W}/mp3/{i:02d}.mp3", "-af",
        "silenceremove=start_periods=1:start_silence=0.03:start_threshold=-50dB:detection=peak,areverse,"
        "silenceremove=start_periods=1:start_silence=0.05:start_threshold=-50dB:detection=peak,areverse", "-ar", "44100", "-ac", "1", t)
    r = dur(t) / d["durs"][i - 1]
    if not .8 <= r <= 1.25: print(f"PERINGATAN kalimat {i:02d}: tempo {r:.2f} (di luar 0,8–1,25)")
    o = f"{W}/sp/{i:02d}.wav"; vo_norm.norm(t, o, f"atempo={r:.5f},apad=whole_dur={d['durs'][i-1]:.3f},atrim=0:{d['durs'][i-1]:.3f}"); files.append(o)
lst, prev = [], 0.0
def sil(x, k):
    f = f"{W}/sp/sil{k}.wav"; run("ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", f"{x:.4f}", f); return f
for k, (s, dd, f) in enumerate(zip(d["starts"], d["durs"], files)):
    if s - prev > 0.001: lst.append(sil(s - prev, k))
    lst.append(f); prev = s + dd
if d["total"] - prev > 0.001: lst.append(sil(d["total"] - prev, 999))
open(f"{W}/list.txt", "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in lst))
run("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/list.txt", "-ar", "44100", "-ac", "1", f"{W}/vo.wav")
run("ffmpeg", "-v", "error", "-y", "-i", f"{W}/vo.wav", "-i", f"{W}/music.wav", "-filter_complex",
    "[0:a]aformat=channel_layouts=mono,asplit=2[v1][vk];[vk]agate=threshold=0.02:ratio=1:attack=5:release=240[key];"
    "[1:a]aformat=channel_layouts=mono,volume=0.26[m];[m][key]sidechaincompress=threshold=0.035:ratio=9:attack=8:release=320:makeup=1[md];"
    "[v1][md]amix=inputs=2:normalize=0:dropout_transition=0,highpass=f=55,acompressor=threshold=-14dB:ratio=3:attack=12:release=220,"
    "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo[a]", "-map", "[a]", "-c:a", "pcm_s16le", f"{W}/mix.wav")
print(W, "vo.wav", round(dur(f"{W}/vo.wav"), 3), "total", d["total"])
