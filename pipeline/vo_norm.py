"""R34: ratakan volume tiap kalimat narasi (RMS bagian bersuara → TARGET dBFS) supaya volume & intensitas tidak naik-turun.
Dipakai build_audio.py & remix_vo.py. Pakai langsung: python3 vo_norm.py IN.wav OUT.wav"""
import subprocess, sys
import numpy as np
TARGET = -18.0
def voiced_rms_db(f, sr=16000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); fr = int(.04 * sr); e = []
    for i in range(0, len(x) - fr, fr // 2):
        s = x[i:i + fr]; v = np.sqrt((s * s).mean())
        if v > .01: e.append(v)
    return 20 * np.log10(np.median(e) + 1e-9) if e else TARGET
def norm(inp, out, extra_af=None):
    g = TARGET - voiced_rms_db(inp)
    af = f"volume={g:.2f}dB,alimiter=limit=0.95:level=false" + (f",{extra_af}" if extra_af else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", inp, "-af", af, "-ar", "44100", "-ac", "1", out], check=True)
    return g
if __name__ == "__main__":
    print(round(norm(sys.argv[1], sys.argv[2]), 2))
