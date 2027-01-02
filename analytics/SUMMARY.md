> **31 Des 2026:** YouTube sekarang dijadwalkan di YouTube Studio, bukan Buffer (55 video s.d. 6 Feb 2027, `youtube/jadwal.json`). **2 Jan: post Studio muncul di Buffer sebagai `via: network` lengkap dengan views** (parabola 31 Des, handover & kulkas 1 Jan) → angka YT per video tetap dari Buffer; Supermetrics YT2 untuk subscriber & views kanal.

# Ringkasan analitik kumulatif — ZunoLoop

_Diperbarui 2 Jan 2027 (review mingguan #7 = 28 Des; berikutnya Senin 4 Jan)._
_Dipadatkan 8 Des; versi lengkap ada di git history (commit f611d48). Detail per hari: `analytics/YYYY-MM-DD.md`; strategi: `STRATEGY.md`._

## Baseline
- Format lama (24 Okt–6 Nov, 60 s): TT 52 · YT 136 · IG 36 views; retensi TT ±12%.
- Followers baseline 10 Nov: TT ±600, YT 17, IG 0. **Terkini: TT 649 (31 Des; following 968; 28 Des 651, 8 Des 658 → −9 dari ±7.700 views) · YT 59 (nilai 30 Des; deret Supermetrics direvisi +3; 19–30 Des 0,74 sub kotor/1.000 views kanal) · IG 14 (28 Des; 7 Des 6).**

## Tren (views matang; ret. = avg tonton ÷ durasi)
| Tanggal | Video | Durasi | TT / ret. | YT | IG / ret. |
|---|---|---|---|---|---|
| 8 Nov | mesin-cuci | 61 s | 218 / 27% | 1.330 | 246 / 20% |
| 9 Nov | kencing-astronot | 88 s | 223 / 13% | 1.146 | 1.237 / 37% |
| 10 Nov | wa-luar-negeri | 115 s | 222 / 13% | 9 ⚠️ | 135 / 23% |
| 11 Nov | gps-einstein | 102 s | 37 ⚠️ / 22% | 1.112 | 1.204 / 37% |
| 12 Nov | newater | 100 s | 784 / 26% | 1.151 | 179 / 28% |
| 13 Nov | air-laut-tawar | 97 s | 669 / 24% | **2.258** | 1.495 / 39% |
| 14 Nov | copenhill | 104 s | **987** / 30–33% | 1.392 | 2.181 / 53% |
| 15 Nov | biogas-sapi | 115 s | 513 / 19% | 1.285 | 618 / 55% |
| 16 Nov | jelantah-pesawat | 105 s | 636 / 16% | 1.704 | 1.399 / 36% |
| 17 Nov | botol-jadi-kaos | 88,6 s | 712 / 18% | 1.334 | 204 / 24% |
| 18 Nov | udara-jadi-air | 84,7 s | 229 / 16% | 1.355 | 1.316 / 45% |
| 19 Nov | co2-jadi-batu | 97,7 s | 145 / 10–17% | 1.052 | 470 / 37% |
| 20 Nov | panas-tubuh | 76 s | 132 / 21–39% | 1.236 | 1.284 / 43% |
| 21 Nov | hp-jadi-medali | 82,7 s | 155 / 9–16% | 980 | 1.369 / 65% |
| 22 Nov | asap-jadi-cincin | 86 s | 147 / 16–27% | 1.015 | 1.312 / 44% |
| 23 Nov | bio-bus | 82,4 s | 132 / 10–17% | 1.071 | 150 / 27% |
| 24 Nov | lalat-bsf | 79,6 s | 123 / 10–19% | 1.453 | 221 / 24% |
| 25 Nov | kopi-gajah | 89,3 s | 118 / 15% | 1.277 | 144 / 18% |
| 26 Nov | air-ink | 102,8 s | 120 / 31% | 1.337 | 1.424 / 44% |
| 27 Nov | keringat-jadi-air | 83,3 s | 138 / 16% | 1.267 | 314 / 54% |
| 28 Nov | minyak-goreng-sawit | 80,9 s | 140 / 42% | 1.235 | 212 / 28% |
| 29 Nov | kapal-terumbu | 90,8 s | 137 / 23% | **2.211** | 341 / 50% |
| 30 Nov | ulat-styrofoam | 90 s | 131 / 24% | 8 ⚠️ tertahan | 1.424 / 50% |
| 1 Des | ampas-kopi-bus | 76,8 s | 164 / 24% | 1.145 | 1.332 / 44% |
| 2 Des | kaca-jadi-pasir | 66,8 s | 122 / 17% | 1.121 | 1.264 / **76%** |
| 3 Des | jalan-plastik | 73,5 s | 127 / 16% | 1.083 | 316 / 36% |
| 4 Des | bakteri-minyak | 75,2 s | 191 / 24% | 1.179 | 1.256 / 39% |
| 5 Des | rambut-salon | 66,1 s | 132 / 21% | 1.147 | 1.293 / 41% |
| 6 Des | kertas-gajah | 66,4 s | **410** / 26% | 1.145 | 1.095 / 36% |
| 7 Des | kentut-sapi | 89,2 s | 163 / 25% | 1.158 | 1.470 / **70%** |
| 8 Des | gas-tpa | 64,1 s | 165 / 23% | 1.297 | 181 / 28% |
| 9 Des | popok-daur-ulang | 63 s | 157 / 16% | 967 | 175 / 25% |
| 10 Des | belatung-luka | 62,8 s | 163 / 27% | 1.074 | **3.224 / 46%** (20 share, 20 save) — rekor IG |
| 10 Des | long-sampah (YT panjang 10:42, 17:00 WIB) | – | – | 26 (±79 j) ✘ | – |
| 11 Des | qris-2-detik (P2) | 59,8 s | 151 / 18% | 559 (1.044 di 13 Des = anomali) | 155 / 25% |
| 12 Des | pesawat-kabut (P2) | 69,3 s | **424** / 21% (31 like) | 1.234 | 1.177 / 35% |
| 13 Des | lift-tidak-jatuh (P2) | 67,3 s | **472** / 29% | 1.192 | **1.285 / 82%** (rekor retensi IG) |
| 13 Des | long-tak-kelihatan (YT panjang 9:30, 17:00 WIB) | – | – | **4 (±6 hari)** ✘ | – |
| 14 Des | listrik-jam-7 (P2) | 80,4 s | 181 / 17% | **1.456** | 570 / 39% |
| 15 Des | tsunami-buoy (P2) | 72,2 s | **466** / 17% | 1.344 | 290 / loop |
| 16 Des | handover-kereta (P2) | 63,7 s | **485** / 30% (32 like, 4 share) | **ERROR (batas harian YT)** | **1.241 / 73%** |
| 16 Des | long-bekas (YT panjang) | – | – | **ERROR (batas harian YT)** | – |
| 17 Des | youtube-cdn (P2) | 53,9 s | 193 / 16% (±50 j) | 1.330 | 230 / 37% |
| 18 Des | jakarta-pompa (P2) | 61,1 s | **558** / 18% | 1.324 | 392 / 36% |
| 19 Des | burung-kabel-pln (P2) | 66,4 s | **545** / 25% (±58 j) | dipindah ke 28 Des | 276 / loop |
| 19 Des | long-jorok (YT panjang) | – | – | **ERROR (batas YT, satu-satunya posting YT hari itu)** | – |
| 20 Des | eskalator (P2) | 68,4 s | **481** / 21% (±34 j) | 1.130 (±26 j; 2 komentar) | 249 / 32% (±26 j) |
| 21 Des | mrt-presisi (P2) | 70,3 s | **548** / 22% | 1.394 | **1.242 / 48%** (terbit 22:03 shareNow) |
| 22 Des | flush-gedung-50 (P2) | 69,5 s | **508** / 28% (±22 j) | YT 23 Des | **1.223 / 86%** (6 save; ±25 j) |
| 23 Des | kontainer-pelabuhan (P2) | 80,6 s | 175 / 20% (±21 j) | YT 24 Des | **1.226 / 64%** (6 save; ±25 j) |
| 23 Des | kontainer-pelabuhan → TT ±44 j | | 213 / 19% | 1.343 (24 Des, ±29 j) | 1.228 / 64% |
| 24 Des | paket-sortir (P2) | 69,0 s | 200 / 20% (±43 j) | 1.222 (25 Des, ±34 j) | 233 / 26% (±49 j) |
| 25 Des | etoll-tanpa-baterai (P2) | 69,4 s | 397 / 22% (±65 j) | 1.292 (27 Des, ±15 j) | 281 / 29% (±50 j) |
| 26 Des | etle-plat (P2) | 65,6 s | 147 / 13% (±64 j) | **ERROR 29 Des (YT)** | 134 / 23% (±73 j) |
| 26 Des | maps-macet (YT lebih dulu; TT/IG 29 Des) | 58,7 s | – | 1.247 (±68 j) | – |
| 27 Des | xray-bandara (P2) | 62,2 s | 370 / 25% (±40 j) | YT 30 Des | 135 / 32% (±49 j) |
| 28 Des | parabola-satelit (P2) | 70,0 s | 307 / **30%** (±16 j) | YT 31 Des | **1.339 / 57%** (±25 j; 3 save) |
| 28 Des | parabola-satelit → ±48 j | | **421 / 30%** | Studio 31 Des | 1.339 / 57% |
| 29 Des | maps-macet (TT/IG) | 58,7 s | 153 / 23% (±24 j) | (YT 26 Des) | 150 / 26% (±25 j) |
| 30 Des | jam-hp-atom (TT/IG) | 59,2 s | 7 (±0,4 j) | **ERROR xray 30 Des** (YT → Studio) | 42 / 31% (±1,4 j) |
| 28 Des | parabola-satelit → matang | | 435 / 30% | **1.290 (Studio 31 Des, ±9 j)** | 1.340 / 57% |
| 30 Des | jam-hp-atom → ±37–49 j | | **78** / 15% | Studio 2 Jan | 184 / 39% |
| 31 Des | magiccom-magnet | 60,7 s | **63** / 17% (±13 j) | Studio | 138 / 25% (±25 j) |
| 1 Jan | kulkas-pindah-panas | 56,2 s | belum diperbarui | 1 Jan 19:30 Studio (+ handover 12:00) | 49 / 18% (±1,4 j) |
| 22 Des | long-teknologi (YT panjang) | – | – | **ERROR (jeda < 24 j, sesuai prediksi)** | – |

## Pola
- **TikTok terkunci ±115–190 sejak 19 Nov**; pengecualian kertas-gajah 421 & pesawat-kabut 411 (keduanya naik di hari ke-2; pesawat 31 like = tertinggi). Belatung (rekor IG) tetap 163 di TT. **15 Des: lift-tidak-jatuh 464 → 3 dari 9 video sejak 6 Des ≥ 400 (0/17 pada 19 Nov–5 Des); ketiganya benda/makhluk kelihatan bergerak, 3 video abstrak tetap 151–168** → dugaan: aturan IG berlaku juga di TT (diuji 15–21 Des).
- **YouTube lantai ±1.000–1.400.** Supermetrics 8 Des: Short ≥ 85 s = 1.440 views & 1,01 sub/1.000; < 85 s = 1.186 & 0,28 (petunjuk). Durasi tidak terlihat memengaruhi views. Feed Shorts 94,9% trafik; ±96% penonton Indonesia. Video panjang: long-sampah 32 views ±94 j, long-tak-kelihatan 1 view ±22 j → 2/2 gagal.
- **Instagram biner:** ±1.100–3.000 bila ada makhluk/benda kelihatan berubah/bertindak vs ±140–470 untuk proses pabrik/fasilitas abstrak. Minggu 4–11 Des: kelihatan rata-rata 1.634 vs abstrak ±165. "Jijik" bukan penentunya. Uji di luar sampel: prediksi P2 12–18 Des (STRATEGY.md).
- **Sudut medis memicu share/save IG:** belatung 20 share + 20 save vs 0–4 video lain.
- **Stok produksi ±4 minggu di depan** (14 Des): urutan `topics.md` baru berdampak ±12 Jan; urutan tayang ada di `antre-buffer.md` (wewenang produksi).
- **Sinyal dini IG (16 Des):** views IG di ±3–6 j sudah memisahkan kelompok akhir (lift 1.220→1.285, pesawat 983→1.177, listrik 126→568). Abstrak kota/infrastruktur P2 bisa 500–600 (listrik), lebih tinggi dari pabrik/sampah lama (±165).
- **TT 17 Des: pola "taruhan bahaya"** — tsunami (abstrak) 61 → 462 di hari ke-2 mematahkan "abstrak < 250". Seri P2: pesawat/lift/tsunami (selamat dari bahaya) 421–469 vs qris/listrik 151–178. Diuji 17–24 Des.
- **Batas 1 posting YouTube/hari (16 Des):** handover Short & long-bekas error; 10 & 13 Des dua posting/hari masih lolos. Video panjang 2/2 gagal (32 & 2 views) dan kini memakan slot Short.
- **19 Des: TT naik level** — 4/5 Short matang 12–16 Des 424–485 (handover abstrak 485 mematahkan "taruhan bahaya"); topik tidak lagi membedakan → fokus ke konversi follow. Prediksi IG 12 Des gagal (1 tepat/4 meleset); sinyal dini IG dihentikan (0/2).
- **IG versi 2 (19 Des):** tinggi bila ada orang/makhluk terbawa/terancam di layar (lift 1.285, kereta 1.241, pesawat 1.177) vs listrik 570, pelampung 290, server 225, qris 155.
- **20 Des: batas YouTube = jeda ±24 j antar-unggahan**, bukan per tanggal: long-jorok 19 Des ditolak walau satu-satunya posting YT hari itu (21,5 j setelah Short). 3/3 error sejak 16 Des < 24 j setelah unggahan sukses. Prediksi: long 22 & 26 Des 17:00 error.
- **20 Des: jakarta-pompa TT 525 dalam ±26 j** — tertinggi sejak copenhill, pertama lewat 400 di hari ke-1. 5/7 Short 12–18 Des ≥ 400; yang tertinggal (youtube-cdn 193, listrik 181) tanpa benda bergerak di layar.
- **21 Des (review #6): TT naik 2 minggu beruntun** (14–19 Des rata-rata 390 / median 459, 4/6 ≥ 400) tetapi **IG −56%** (498 / median 341; 6 Short infrastruktur beruntun, hanya handover ≥ 1.000). Tontonan > 100% durasi (tsunami, burung) tidak menaikkan reach IG. YT per video +26% tetapi total minggu −28% (2 slot hilang).
- **22 Des: TT naik terus di hari ke-2/3** (burung 449 → 545); 7 Short 14–20 Des TT 419 / median 481, 5/7 ≥ 400. **IG terkunci ±230–400 untuk semua Short infrastruktur sejak 17 Des**, termasuk yang ada makhluk/orang (burung 276, eskalator 249) → prediksi IG v2 dihentikan; uji per kelompok 22 Des–28 Jan (17 infra vs 21 makhluk/medis). YT: hari tanpa Short = 54–60 views & 0 sub.
- **23 Des: "kabin berpenumpang"** — MRT IG 1.242 (infra pertama ≥ 1.000 sejak 16 Des). lift/pesawat/kereta/MRT = 4/4 IG ≥ 1.000 & TT ≥ 400; infra lain IG 155–570 (eskalator 251). TT lantai ≥ 400 selesai berhasil (4/5); 6/7 Short 15–21 Des ≥ 400. Long 22 Des error → jeda 24 j YT 1/1 tepat.
- **24 Des: TT views 3×, followers tetap** — 654 vs 658 (8 Des), ≈ −0,7/1.000 views TT; konversi = masalah utama target 1.000. flush-gedung-50 IG 1.223 / ret. 86% / 6 save = infra ke-5 ≥ 1.000, tanpa kabin (toilet = dekat tubuh); 4/5 infra IG ≥ 1.000 ret. IG ≥ 48%. YT kini 1 Short/hari berjarak 24 j s.d. 2 Jan; MRT +3 sub.
- **24 Des — bedah Buffer 46 Short (8 Nov–22 Des, 103.549 views):** IG ditentukan retensi (median 44% untuk ≥ 1.000 vs 29%; 0 video ≥ 1.000 di bawah 35%) · TT ditentukan periode akun (median 677 → 135 → 494), bukan topik · YT rata 1.000–1.450 (outlier laut/kapal ±2.200) · durasi tak berpengaruh · share/save hanya medis/tubuh + copenhill · komentar 0,28 & like 23,4 per 1.000 views. Terbanyak total: copenhill 4.886, belatung 4.882, air-laut 4.527. Sejak 24 Des sumber data hanya Buffer (followers dari Ari).
- **25 Des: kontainer-pelabuhan IG 1.226 / ret. 64%** (159 di ±1,5 j) = infra ke-6 IG ≥ 1.000, ke-2 tanpa kabin → IG ditentukan retensi, bukan kelompok topik (6/6 infra ≥ 1.000 ret. ≥ 35%). TT kontainer 175 (±21 j): TT & IG memilih video berbeda. Story IG flush 8 views (IG 6 followers) → Story dihentikan. YT kanal 0,83 sub/1.000 views (12–22 Des).
- **26 Des: TT menolak "sistem tak terlihat"** — listrik 183, cdn 195, kontainer 213, paket 162 (+ qris 151) vs 9 video bahaya/gerak sejak 12 Des 430–624. paket-sortir = video pertama sejak cdn yang rendah di TT **dan** IG (162/230; ret. IG 25% di jam pertama). Buffer 25 Des–1 Jan: 8 Short sistem/rumah tangga beruntun → prediksi TT ≤ 2/8 ≥ 400. YT jeda 23 j 59 m 43 d lolos (paket). topics.md: dinding-es-fukushima naik ke-2; hanya 7 `[ ]` tersisa (0 P1).
- **27 Des: etoll TT 305 di ±19 j** = video sistem tertinggi pada umur itu (paket 162, kontainer 175) → prediksi "8 sistem" terancam; prediksi "taruhan bahaya" selesai 4/5 (kontainer 225 ±67 j). Minggu 19–25 Des: retensi TT 22,3% (+6 poin) tetapi views TT −3%; IG terbelah retensi (≥ 48% → 1.227–1.247; < 35%/loop → 233–281). YT sub/1.000 turun ke 0,73 (13–24 Des). Prediksi baru "TT dini ±20 j".
- **28 Des (review #7): IG pulih, TT tertahan** — 5 Short matang 21–25 Des vs 14–18 Des: IG +54% (median 394 → 1.229; 3/5 ≥ 1.000; save 2 → 15), TT −4% walau retensi TT 14,8% → 22,0%, YT/Short −5%. Kabin/tubuh (MRT 3.214 total, flush 3.007) vs sistem tak terlihat (paket 1.664; etle TT 88 di ±18 j = hari-1 terendah seri P2). **Konversi follow per 1.000 views: YT 0,80 · IG ±0,5 (6 → 14) · TT −1,1 (658 → 651)** → views TT tidak menjadi followers. Buffer 28 Des–4 Jan = 8 sistem beruntun. P1 `[ ]` habis setelah ludah-kelelawar → 6 usulan Part 2.
- **29 Des: YouTube = sumber views & sub, hari tanpa Short ≈ nol** — 15–26 Des: 9 hari ber-Short ±1.351 views/hari & +9 sub; 3 hari tanpa Short 54–114 views & 0 sub (0,73 sub kotor/1.000). Produksi menjadwalkan 12 long YT 3–28 Jan (permintaan Ari) dan menunda Short YT sampai long terjadwal; 2 long sebelumnya 32 & 2 views. Perkiraan bila pola sama: −±20.000 views & −±15 sub di Jan; uji long-ginjal 3 Jan (≥ 300 views/72 j). Seri sistem TT: etoll 397, etle 147, xray 265 (0/3 ≥ 400).
- **30 Des: YouTube etle-plat 29 Des ERROR** ("daily posting limit"); produksi: Buffer gratis kini menolak posting otomatis YouTube ("not available on the Free plan right now") → long-ginjal & 5 Short YT tak bisa dijadwalkan; 4 post YT tersisa (30 Des–2 Jan) berisiko. YT = ±90% views harian (16–27 Des: hari ber-Short 1.339 views & +1 sub vs tanpa Short 54–114 & 0). **Retensi IG dini 5/5** (parabola sistem 37% di ±1,4 j → 1.339 / ret. 57%; 4 lainnya 24–33% → 134–285). TT video sistem ±300–400 (etoll 398, xray 370, parabola 307 ±16 j), bukan < 250.
- **31 Des: YouTube pindah ke YouTube Studio** — xray YT 30 Des error walau 48 j setelah posting sukses → Buffer gratis memblokir YouTube (bukan jeda 24 j). YT 2 malam tanpa Short (29–30 Des). Studio: 55 video s.d. 6 Feb; 2 Short/hari pada 1, 2, 4, 6, 8 Jan (uji alami frekuensi). Angka YT per video tidak lagi ada di Buffer; hanya total kanal Supermetrics. TT 649 (−2 dari ±1.100 views sejak 28 Des, likes +34). parabola = satu-satunya ≥ 400 TT & ≥ 1.000 IG dari 6 Short 24–29 Des (retensi IG 57%, TT 30%).
- **2 Jan: TT turun 2 minggu beruntun pada seri sistem/rumah tangga** — 7 Short 24–30 Des TT 266 / median 258 (−42% vs 17–23 Des), jam-hp 78 & magiccom 63 = terendah seri P2, walau retensi TT naik (20,9% vs 15,7%); IG 352 / median 184 (−50%). YT via Studio pulih (parabola 1.290 dalam ±9 j; 29–30 Des tanpa Short 57 & 23 views). Prediksi baru: medis/makhluk 5–11 Jan vs sistem 2–9 Jan.
- **Komentar hampir nol** sejak 22 Nov (22 Des: YT eskalator 2) (IG belatung 2); first comment Buffer berbayar.

## Platform (rata-rata terkini)
- 2 Jan: 7 Short matang 24–30 Des TT 266 / median 258 (5,1×; 1/7 ≥ 400) · YT ±1.300/Short (9,6×; 6 terkirim 24–31 Des, 2 error) · IG 352 / median 184 (9,8×; 1/7 ≥ 1.000); ret. TT 20,9%, IG 33,2%; vs 17–23 Des TT −42%, IG −50%.
- 31 Des: 6 Short matang 24–29 Des TT 291 / median 311 (5,6×; 1/6 ≥ 400) · YT 6 Short 23–28 Des 1.285 (9,4×) · IG 380 / median 193 (10,6×; 1/6 ≥ 1.000); ret. TT 22,0%, IG 32,4%.
- 30 Des: 7 Short 23–29 Des TT 281 / median 275 (5,4×; 6 video, maps belum) · YT 6 Short 23–28 Des 1.280 (9,4×) + 1 error · IG 499 / median 235 (13,9×; 2/7 ≥ 1.000); ret. TT 21,3%.
- 29 Des: 7 Short 21–27 Des TT 333 / median 265 (6,4×; xray hari-1) · YT 6 Short 1.301 (9,6×) · IG 642 / median 283 (17,8×; 3/7 ≥ 1.000).
- **Review #7 (5 Short matang 21–25 Des vs 14–18 Des):** TT 381 / median 396 vs 396 / 472 (−4%; 7,3×) · YT/Short 1.291 vs 1.354 (−5%; 9,5×) · IG 845 / median 1.229 vs 547 / 394 (+54%; 23,5×; 3/5 vs 1/5 ≥ 1.000); ret. TT 22,0% vs 14,8%. Sub YT 0,73/1.000 (19–25 Des) vs 0,87 (14–18 Des). Terbaik: mrt-presisi (3.214); terburuk matang: paket-sortir (1.664).
- 27 Des: 7 Short 19–25 Des TT 404 / median 486 (7,8×; 4/7 ≥ 400) · YT 5 Short 1.292 (9,5×; total −19%) · IG 679 / median 281 (18,9×; 3/7 ≥ 1.000); ret. TT 22,3%. vs 12–18 Des: TT −3%, YT/Short −3%, IG −9% (median −51%). Sub YT 0,73/1.000 (13–24 Des).
- 26 Des: 7 Short 18–24 Des TT 442 / median 512 (8,5×; 5/7 ≥ 400) · YT 5 Short 1.326 (9,8×; total −7%) · IG 693 / median 393 (19,3×; 3/7 ≥ 1.000; 14 save); ret. TT 21,8%. vs 11–17 Des: TT +27%, YT/Short +11%, IG −2% (median −31%). Sub YT 0,82/1.000 (12–23 Des).
- 25 Des: 7 Short 17–23 Des TT 438 / median 511 (8,4×; 5/7 ≥ 400) · YT 5 Short 1.321 (9,7×; total −5%) · IG 693 / median 393 (19,3×; 3/7 ≥ 1.000); ret. TT 21,4%. vs 10–16 Des: TT +28%, YT/Short +15%, IG −42%. Sub YT 0,83/1.000 (12–22 Des).
- 24 Des: 7 Short 16–22 Des TT 480 / median 508 (9,2×; 6/7 ≥ 400) · YT 4 Short 1.336 (9,8×; total −33%) · IG 695 / median 393 (19,3×; 3/7 ≥ 1.000); ret. TT 22,8%. vs 9–15 Des: TT +63%, YT/Short +18%, IG −33%. Sub YT ±0,9/1.000 (13–21 Des); TT ≈ −0,7/1.000 (8–23 Des).
- 23 Des: 7 Short 15–21 Des TT 472 / median 493 (9,1×) · YT 5 Short 1.312 (9,6×; total −17%) · IG 560 / median 290 (15,6×); ret. TT 21,4%. vs 8–14 Des: TT +88%, YT/Short +16%, IG −45%. Sub YT ±0,7/1.000 (13–20 Des).
- 22 Des: 7 Short 14–20 Des TT 419 / median 481 (8,1×) · YT 5 Short 1.331 (9,8×; total −13%) · IG 464 / median 290 (12,9×); ret. TT 20,7%, IG 43,5%. vs 7–13 Des: TT +69%, YT/Short +22%, IG −59%. Sub YT ±0,9/1.000 (13–19 Des).
- **Review #6 (14–19 Des, 6 Short vs 7–13 Des, 7 Short):** TT 390 vs 246 (+59%; median 459 vs 164) · YT 1.364 vs 1.086 per Short (+26%; total 5.456 vs 7.600, −28%) · IG 498 vs 1.140 (−56%; median 341 vs 1.178); ret. TT 20,8% vs 18,2%, IG 46,5% vs 44,3%; durasi 66,3 vs 67,9 s; sub YT ±0,5 vs ±0,7/1.000. Terbaik: jakarta-pompa (TT 558); terburuk: youtube-cdn (TT 193, IG 230).
- 20 Des: 7 Short 12–18 Des TT 394 / median 468 (7,6×) · YT 6 Short 1.314 (9,7×) · IG 736 / median 570 (20,4×); ret. TT 21,2%, IG 50,7%. vs 7 Short 5–11 Des: TT +105%, YT +24%, IG −35%. Sub YT ±0,9/1.000 views (9→17 Des).
- 19 Des: 5 Short matang 12–16 Des TT 406 / median 466 (7,8×) · YT 6 Short 12–18 Des 1.304 (9,6×) · IG 913 / median 1.177 (25,4×); ret. TT 22,8%, IG 57,6%. vs 5 Short 5–11 Des: TT +153%, YT +27%, IG −17%. Sub YT ±0,7/1.000 views (9→18 Des).
- 17 Des: 7 Short 9–15 Des TT 286 / median 178 (5,5×) · YT 1.121 (8,2×) · IG 1.010 / median 569 (28,1×); ret. TT 20,9%, IG 42,0%. Sub YT ±0,6/1.000 views (9→16 Des).
- 16 Des: 7 Short 8–14 Des TT 243 / median 168 (4,7×) · YT 1.086 (8,0×) · IG 985 / median 568 (27,4×); ret. TT 21,7%, IG 40,1%. Sub YT ±0,5/1.000 views (deret Supermetrics direvisi; koreksi atas ±1,0).
- 15 Des: 7 Short 7–13 Des TT 241 / median 164 (4,6×) · YT 1.057 (7,8×) · IG 1.104 (30,7×); ret. TT 22,7%, IG 44,3%. YT ±1,0 sub/1.000 views (8–14 Des).
- **Review #5 (7–13 Des vs 30 Nov–6 Des, 7 vs 7):** TT 190 vs 185 (median 163 vs 133) · YT 1.043 vs 976 · IG 1.086 vs 1.140; ret. TT 22,6% vs 16,7%, IG 40,2% vs 45,8%; durasi 67,9 vs 73,5 s.
- 13 Des: 6 video 6–11 Des TT 203 (3,9×) · YT 1.127 (8,3×) · IG 1.040 (28,9×); ret. TT 22,7%, IG 38,1%.
- 12 Des: 7 video 4–10 Des TT 197 (3,8×) · YT 1.134 (8,3×) · IG 1.218 (33,8×); ret. TT 23,2%, IG 40,5%.
- 11 Des: 6 video 4–9 Des TT 202 (3,9×) · YT 1.173 (8,6×) · IG 910 (25,3×); ret. TT 22,2%, IG 41,4%.
- Review #4 (30 Nov–6 Des vs 23–29 Nov, dihitung 7 Des): per video TT 143 vs 130 · YT 1.122 vs 1.408 · IG 1.095 vs 402.
- 28 Nov: 17 video maskot TT 355 · YT 1.249 · IG 899.

## Eksperimen selesai
Durasi pendek untuk TT: gagal · baris 1 "Judul?!": gagal · video jawaban komentar: gagal (0 komentar) · CTA biner: sebagian 11–21 Nov · IG kotoran vs non: Nov terkonfirmasi, **uji ulang 6–10 Des membantah → aturan dicabut 11 Des**.

## Syarat naik ke 2 video/hari (dicek Senin)
(a) views ≥ 2× baseline di ≥ 2 platform · (b) retensi TT ≥ 30% · (c) tak ada produksi gagal/post error minggu itu.
- Review 16, 23, 30 Nov, 7 Des, 14 Des, 21 Des, 28 Des → **TETAP 1/hari**. 28 Des: a ✔ (TT 7,3×, YT 9,5×, IG 23,5×) · b ✘ 22,0% · c ✘ (long YT 22 Des error). Stok Buffer TT/IG s.d. 4 Jan; antre-buffer s.d. 3 Feb 2027. 21 Des: a ✔ (TT 7,5×, YT 10,0×, IG 13,8×) · b ✘ 20,8% · c ✘ (3 error YT 16 & 19 Des; produksi 20 Des dilewati menunggu izin P2). Stok Buffer s.d. 25 Jan 2027. 14 Des: a ✔ · b ✘ 22,6% · c ✘ (produksi 12 Des tertunda, key Gemini hilang). Stok produksi s.d. 11 Jan 2027 (±4 minggu).
