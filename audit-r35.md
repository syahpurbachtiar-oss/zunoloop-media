# Audit R35 (mulai 11 Des 2026) — semua Short & long yang belum tayang

Cek per video: (1) ucapan vs teks — `pipeline/vo_phon.py` (fonetik, singkatan ganda) + cek ulang manual baris CEK; (2) benda tembus benda; (3) gambar sesuai dunia nyata (lembar 2 frame/kalimat dari mp4 akhir, `exp/shotsheet.py`); (4) fakta naskah vs sumber; (5) durasi.
Vonis: **aman** / **direvisi** (aset Buffer diganti ?v=N+1) / **ditarik**.

| video | tayang | ucapan | visual | vonis | catatan |
|---|---|---|---|---|---|
| qris-2-detik | 11 Des | "QRIS" terbaca "kyu-er-es" → diambil ulang "Kyu-ris" (kalimat 1, 2, 15); vo_phon 0 CEK | kabel data menembus rak server → dipindah ke baki kabel di atas rak + kabel turun ke atap rak | **direvisi** | lint 0, qc 0, zfight 0; Buffer YT/TT/IG → ?v=4 (59,8 dtk). Durasi 60 dtk (< 85) |
