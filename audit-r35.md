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
| mrt-presisi | 21 Des | 0 CEK | sesuai (1 jalur Lebak Bulus–Bundaran HI, 6 gerbong, PSD) | **aman** | |
| flush-gedung-50 | 22 Des | CEK palsu (salah geser waktu sampul) → dicek ulang manual: benar | sesuai | **aman** | |
| kontainer-pelabuhan | 23 Des | "quay crane" (TTS "kuey kren") terdengar "kren-kren" → diambil ulang "kii-kreyn" (= /kiː kreɪn/) | sesuai | **direvisi** (render) | ikut diganti di segmen long-belanja |
| paket-besok-sampai | 24 Des | 0 CEK | sesuai | **aman** | |
| etoll-tanpa-baterai | 25 Des | CEK palsu (geser waktu) → benar | sesuai | **aman** | |
| etle-plat | 26 Des | 0 CEK | sesuai; catatan kecil: kotak surat merah gaya Amerika | aman (catatan) | |
| xray-bandara | 27 Des | 0 CEK | sesuai | **aman** | |
| parabola-satelit | 28 Des | 0 CEK | bola Bumi = bercak acak → peta bumi asli, 108° BT tepat menghadap slot satelit | **direvisi** (render) | ikut diganti di segmen long-sinyal |
| maps-macet / jam-hp-atom / magiccom-magnet / kulkas-pindah-panas / microwave-luar-dulu / pdam-lantai-30 / bensin-ke-spbu / darah-donor / kapsul-usus | 29 Des–6 Jan | ucapan: dicek ulang setelah kuota Gemini pulih | sesuai | aman (visual) | |
| jalan-tol-udara | 7 Jan | dicek ulang | sesuai | aman (visual) | |
| bmkg-hujan | 8 Jan | kalimat 1 & 2 "BMKKG" (tertangkap vo_phon) → diambil ulang, 3 kali dengar = "be-em-ka-ge" | Bumi karangan → peta asli + awan fbm, Bumi diam (geostasioner) di 140,7° BT; awan badai tumpukan bola → cumulonimbus dari puff lembut (dasar datar, landasan di puncak); layar IR & radar & peta prakiraan diberi garis pantai asli; awan sampul diganti | **direvisi** (render) | |

## Pembaruan 11 Des sore
- **Take "Follow, besok…" bersama (rb/fol)** terdengar "Follow, *bisa* kita bongkar" (3× dengar) → diganti take baru (2× dengar: "Follow, besok kita bongkar yang lain") di: burung-kabel-pln, etle-plat, jam-hp-atom, bensin-ke-spbu, bmkg-hujan, kontainer-pelabuhan (juga "pesab"), microwave-luar-dulu. Semua dirender ulang → **direvisi**.
- microwave-luar-dulu kalimat 2 "Gelombangnya" terdengar "ke-lo-mag-nya" → diambil ulang (juga di segmen long-dapur).
- long-teknologi: hub kalimat 1, 3, 4 "QRIS" → "Kyu-ris" (diambil ulang, didengar ulang); segmen QRIS & ILS ikut revisi Short-nya.
- long-kota: segmen listrik (peta asli + lantai generator) & tsunami (peta Pasifik asli) dirender ulang.
- long-belanja: segmen peti kemas ("kii-kreyn"); long-sinyal: segmen parabola (bumi asli); long-dapur: segmen microwave.
- Buffer diganti: qris ?v=4, pesawat-kabut ?v=4, listrik-jam-7 ?v=4, tsunami-buoy ?v=4, jakarta-pompa ?v=4, long-tak-kelihatan ?v=2, long-bekas ?v=2. Antre: video revisi memakai `?v=r35`.
- Catatan alat: transkripsi Gemini tidak stabil untuk vokal halus (falo/folo, besok/besak); yang dipakai sebagai vonis: suku kata ganda, singkatan, dan kata yang berubah arti (besok→bisa) yang muncul konsisten di ≥2 dengar.

## Pembaruan 11 Des malam (final)
- **long-dapur**: hub kalimat 7 "Kalau kamu suka *dibongkar* begini" terdengar "suka *luangkan* begini" (fonetik + transkripsi sepakat) → diambil ulang (2× dengar: "memindahkan panas … dibongkar begini"), hub dirender ulang (lint 0, qc 0, zfight 0), dirakit ulang, decode 0 error, dipublikasi → **direvisi**. Antre: `?v=r35b`.
- **long-teknologi hub**: 2 CEK palsu ("Whoosh" dilafalkan "wush" = benar; kalimat 10 didengar ulang: "yang ngerem kereta MRT" benar) → aman.
- **Cek ulang vo_phon pada final.mp4 hasil revisi**: bmkg 0, microwave 0, parabola 0, bird 0, pompa 0 CEK. Sisanya (spbu 2/3/9, peti 10, dart 7, grid 9/11, etle 10, jamatom 1, qris 12, ils 6/10) = jendela dengar terpotong di awal kalimat atau "BBM" dieja be-be-em (benar). Audio kalimat-kalimat itu tidak berubah sejak audit pagi dan saat itu lolos; tidak ada yang tertangkap ≥2 kali → aman. spbu 2 & 3 juga sudah didengar ulang per kalimat: benar.
- Ringkasan: **aman 16** (lift, handover, youtube-cdn, eskalator, mrt, flush, paket, etoll, xray, maps, magiccom, kulkas, pdam, darah, kapsul, jalan-tol-udara) · **direvisi Short 13** (qris, pesawat-kabut, listrik-jam-7, tsunami-buoy, jakarta-pompa, burung-kabel-pln, kontainer, etle, parabola, jam-hp-atom, microwave, bensin-ke-spbu, bmkg) · **direvisi Long 7** (tak-kelihatan, bekas, kota, teknologi, belanja, sinyal, dapur) · long-jorok & long-baca aman · **ditarik 0**.
- Belum diputuskan (perlu Ari): durasi video "mode geber" 52–81 s tidak dipanjangkan; rumah bergaya Eropa di beberapa video; kotak surat merah gaya AS di etle; label "Amerika Utara" terpotong di tsunami.
