# Audit R35 (mulai 11 Des 2026) — semua Short & long yang belum tayang

Cek per video: (1) ucapan vs teks — `pipeline/vo_phon.py` (fonetik, singkatan ganda) + cek ulang manual baris CEK; (2) benda tembus benda; (3) gambar sesuai dunia nyata (lembar 2 frame/kalimat dari mp4 akhir, `exp/shotsheet.py`); (4) fakta naskah vs sumber; (5) durasi.
Vonis: **aman** / **direvisi** (aset Buffer diganti ?v=N+1) / **ditarik**.

| video | tayang | ucapan | visual | vonis | catatan |
|---|---|---|---|---|---|
| qris-2-detik | 11 Des | "QRIS" terbaca "kyu-er-es" → diambil ulang "Kyu-ris" (kalimat 1, 2, 15); vo_phon 0 CEK | kabel data menembus rak server → dipindah ke baki kabel di atas rak + kabel turun ke atap rak | **direvisi** | lint 0, qc 0, zfight 0; Buffer YT/TT/IG → ?v=4 (59,8 dtk). Durasi 60 dtk (< 85) |
| pesawat-kabut | 12 Des | vo_phon 0 CEK | pesawat lain & garis tunggu ILS berdiri di RUMPUT → taxiway beraspal 23 m + garis tengah kuning; panel autopilot melayang di ruang kosong → dasbor kokpit | **direvisi** | lint 0, qc 0, zfight 0; Buffer YT/TT/IG → ?v=4 |
| lift-tidak-jatuh | 13 Des | 1 CEK (kalimat 2) dicek ulang manual: "dua ratus empat puluh enam meter" terdengar benar → aman | menara uji Rottweil, governor, baji rem, peredam: sesuai | **aman** | |
| long-tak-kelihatan | 13 Des (17:00) | 7 bagian, 1 CEK palsu (Navajo "nation" = benar) | bola dunia di segmen keringat = bercak acak → peta bumi asli (kit/earth.js, Natural Earth) | **direvisi** (render ulang segmen + rakit ulang) | |
| listrik-jam-7 | 14 Des | 1 CEK palsu (sisa kata kalimat tetangga) | peta Jawa–Bali = gumpalan karangan → garis pantai asli Natural Earth 1:10m + posisi pembangkit dari koordinat asli; generator PLTA melayang → lantai generator beton | **direvisi** (render) | |
| tsunami-buoy | 15 Des | "DART" terdengar "dat" (lafal Inggris) → aman | peta Jepang & Amerika Utara = bentuk karangan → peta Pasifik asli (Natural Earth 1:50m), titik episentrum/DART/Crescent City dari koordinat asli | **direvisi** (render) | |
| handover-kereta | 16 Des | 0 CEK | sesuai | **aman** | |
| long-bekas | 16 Des (17:00) | 6 bagian; kalimat "dek kayunya" di segmen kapal terdengar "de-ka-yu-e … ji-ta" → diambil ulang | sesuai | **direvisi** (render ulang segmen kapal + rakit ulang) | |
| youtube-cdn | 17 Des | 1 CEK ("cache" dilafalkan Inggris) → aman | sesuai | **aman** | |
| jakarta-pompa | 18 Des | 0 CEK | kepala maskot terpotong di tepi bawah (pembuka & penutup) → kamera dibenahi, maskot utuh | **direvisi** (render) | |
| burung-kabel-pln | 19 Des | 0 CEK | burung, kaki, tiang beton, isolator sesuai; CATATAN: deretan rumah bergaya Eropa (bukan rumah Indonesia) — dipakai di banyak video | aman (catatan rumah → tanya Ari) | |
| eskalator | 20 Des | 0 CEK | sesuai | **aman** | |
