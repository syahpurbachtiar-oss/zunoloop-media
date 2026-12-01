"""KISI R34 — suara narator harus SAMA di semua kalimat (jenis suara, intensitas, volume).

Pakai: python3 voice_gate.py WORKDIR [WORKDIR ...]
Membaca WORKDIR/mp3/NN.mp3. Per kalimat dihitung: nada dasar (F0 median, Hz), kecerahan suara (spectral
centroid, Hz) dan kekerasan (RMS dB bagian bersuara). Dibandingkan dengan acuan Puck (narator ZunoLoop).
GAGAL (exit 1) bila:
  - ada kalimat F0 di luar 75–160 Hz                         → suara lain (mis. suara perempuan)
  - median F0 workdir beda >15% dari acuan Puck 110 Hz       → seluruh video suara lain
  - median warna (centroid) beda >25% dari acuan 1090 Hz      → warna suara lain
  - volume kalimat di sp/ (setelah build_audio) selisih >2,5 dB → volume tidak rata
Kasus: long form "8 Sampah Jadi Berguna" (1 Des 2026) — beberapa bab terdengar suara perempuan, volume naik-turun antar bab.
"""
import glob, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SR = 16000


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32)


def feats(x):
    fr, hop = int(.04 * SR), int(.02 * SR)
    f0s, cents, rms = [], [], []
    win = np.hanning(fr)
    freqs = np.fft.rfftfreq(fr, 1 / SR)
    for i in range(0, len(x) - fr, hop):
        s = x[i:i + fr] - x[i:i + fr].mean()
        e = np.sqrt((s * s).mean())
        if e < .02:
            continue
        ac = np.correlate(s, s, 'full')[fr - 1:]
        lo, hi = int(SR / 400), int(SR / 70)
        k = lo + int(np.argmax(ac[lo:hi]))
        if ac[k] > .35 * ac[0]:
            f0s.append(SR / k)
            sp = np.abs(np.fft.rfft(s * win))
            cents.append((freqs * sp).sum() / (sp.sum() + 1e-9))
            rms.append(20 * np.log10(e + 1e-9))
    if not f0s:
        return 0, 0, -99
    return float(np.median(f0s)), float(np.median(cents)), float(np.median(rms))


REF_F0, REF_C = 110.0, 1090.0  # acuan Puck (median 155 kalimat long form yang benar, 1 Des 2026)


def gate(dirs, quiet=False, mp3="mp3"):
    bad = []
    for d in dirs:
        name = os.path.basename(os.path.normpath(d)); rows = []
        for f in sorted(glob.glob(f"{d}/{mp3}/*.mp3")):
            rows.append((os.path.basename(f)[:2], *feats(load(f))))
        if not rows: continue
        F = float(np.median([r[1] for r in rows])); Cn = float(np.median([r[2] for r in rows]))
        for n, f0, c, r in rows:
            why = [] if 75 <= f0 <= 160 else [f"F0 {f0:.0f}Hz di luar 75–160 (suara lain?)"]
            if why: bad.append((name, n, why))
            if not quiet: print(f"{name} {n} F0 {f0:5.0f}Hz warna {c:5.0f}Hz {'<<< ' + '; '.join(why) if why else ''}")
        why = []
        if abs(F / REF_F0 - 1) > .15: why.append(f"median F0 {F:.0f}Hz ≠ acuan {REF_F0:.0f}±15% (suara bukan Puck)")
        if abs(Cn / REF_C - 1) > .25: why.append(f"warna {Cn:.0f}Hz ≠ acuan {REF_C:.0f}±25%")
        sp = sorted(glob.glob(f"{d}/sp/[0-9][0-9].wav"))
        if sp:
            import vo_norm
            v = [vo_norm.voiced_rms_db(f) for f in sp]
            if max(v) - min(v) > 2.5: why.append(f"volume kalimat {min(v):.1f}..{max(v):.1f} dB (selisih >2,5 dB; jalankan build_audio.py terbaru)")
        if why: bad.append((name, "*", why))
        print(f"{name}: {len(rows)} kalimat, median F0 {F:.0f} Hz, warna {Cn:.0f} Hz {'<<< ' + '; '.join(why) if why else 'OK'}")
    print(f"suara: bermasalah {len(bad)}")
    return bad


if __name__ == "__main__":
    sys.exit(1 if gate(sys.argv[1:]) else 0)
