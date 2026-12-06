# Ringkasan analitik kumulatif — ZunoLoop

_Terakhir diperbarui: 6 Des 2026 (harian; review mingguan #1 = 16 Nov, #2 = 23 Nov, #3 = 30 Nov; berikutnya Senin 7 Des)._
_3 Des: dipadatkan (versi lengkap 8–29 Nov ada di git history file ini, commit 327a682). Detail per hari di `analytics/YYYY-MM-DD.md`; strategi di `STRATEGY.md`._

## Baseline
- Format lama (tips gaya hidup kota, 24 Okt–6 Nov, 60 s): rata-rata views TT 52 · YT 136 · IG 36; retensi TT ±12% (avg 7 s).
- Followers baseline (dari Ari, 10 Nov): TikTok ±600, YouTube 17, IG 0.
- Followers terkini (vidIQ, 6 Des): TikTok 658 (following 968) · YouTube 41 · Instagram 7 (5 Des) (riwayat di `followers.csv`).

## Tren (views matang; ret. = avg tonton ÷ durasi)
| Tanggal | Video | Durasi / catatan | TT views / ret. | YT views | IG views / ret. |
|---|---|---|---|---|---|
| 8 Nov | mesin-cuci | 61 s, 3D cara kerja | 218 / 27% | 1.330 | 246 / 20% |
| 9 Nov | kencing-astronot | 88 s, hook jijik | 223 / 13% | 1.146 | 1.237 / 37% |
| 10 Nov | wa-luar-negeri | 115 s, maskot, 20:00 | 222 / 13% | 9 ⚠️ | 135 / 23% |
| 11 Nov | gps-einstein | 102 s | 37 ⚠️ / 22% | 1.112 | 1.204 / 37% |
| 12 Nov | newater-singapura | 100 s, "toilet" | **784** / 26% | 1.151 | 179 / 28% |
| 13 Nov | air-laut-tawar | 97 s | 669 / 24% | **2.258** | 1.495 / 39% |
| 14 Nov | copenhill | 104 s, CTA biner | **987** / 30–33% | 1.392 | **2.181 / 53%** |
| 15 Nov | biogas-sapi | 115 s | 513 / 19% | 1.285 | 618 / 55% |
| 16 Nov | jelantah-pesawat | 105 s | 636 / 16% | 1.704 | 1.399 / 36% |
| 17 Nov | botol-jadi-kaos | 88,6 s | 712 / 18% | 1.334 | 204 / 24% |
| 18 Nov | udara-jadi-air | 84,7 s | 229 / 16% | 1.355 | 1.316 / 45% |
| 19 Nov | co2-jadi-batu | 97,7 s, konsep tak terlihat | 145 / 10–17% | 1.052 | 470 / 37% |
| 20 Nov | panas-tubuh-stockholm | 76 s | 132 / 21–39% | 1.236 | 1.284 / 43% |
| 21 Nov | hp-jadi-medali | 82,7 s | 155 / 9–16% | 980 | 1.369 / 65% |
| 22 Nov | asap-jadi-cincin | 86 s | 147 / 16–27% | 1.015 | 1.312 / 44% |
| 23 Nov | bio-bus | 82,4 s, kotoran | 132 / 10–17% | 1.071 | 150 / 27% |
| 24 Nov | lalat-bsf | 79,6 s, serangga | 123 / 10–19% | 1.453 | 221 / 24% |
| 25 Nov | kopi-gajah-v2 | 89,3 s, kotoran | 118 / 15% | 1.277 | 144 / 18% |
| 26 Nov | air-ink-v2 | 102,8 s | 120 / 31% | 1.337 | 1.424 / 44% |
| 27 Nov | keringat-jadi-air | 83,3 s, cairan tubuh | 138 / 16% | 1.267 (2 komen) | 314 / 54% |
| 28 Nov | minyak-goreng-sawit | 80,9 s, video jawaban komentar (gagal: 0 komen) | 140 / 42% | 1.234 | 211 / 29% |
| 29 Nov | kapal-terumbu | 90,8 s, tempat luar negeri | 137 / 23% | **2.198** | 339 / 50% |
| 30 Nov | ulat-styrofoam | ±90 s, serangga akrab | 129 / 24% | **4 ⚠️ tertahan** | 1.423 / 50% |
| 1 Des | ampas-kopi-bus | 76,8 s, limbah akrab (post TT error di Buffer, tapi tayang lewat post lain) | **162** / 24% | 1.149 | 1.327 / 44% |
| 2 Des | kaca-jadi-pasir | 66,8 s, benda sehari-hari | 121 / 29% | 1.111 | 1.261 / **76% (rekor ret. IG)** |
| 3 Des | jalan-plastik | 73,5 s, proyek di India | 126 / 24% (1 komen) | 1.076 (turun dari 1.177) | 315 / 36% |
| 4 Des | bakteri-minyak | 75,2 s, zat kelihatan berubah (awal) | **183** / 24% (tertinggi sejak 18 Nov) | 1.146 | **1.103 / 40%** (±13,5 j) |
| 5 Des | rambut-salon | 66,1 s | belum terupdate | 804 di ±3,6 jam | belum terupdate |

Catatan: angka 8–18 Nov & beberapa ret. TT berupa rentang (awal → matang) dari laporan harian; YT 19–27 Nov dari vidIQ 3 Des.

## Pola yang terbukti
- **TikTok terkunci ±115–160 views sejak 18 Nov (15 video beruntun)** apa pun topik, caption ("Judul?!" gagal 28 Nov), durasi (76–103 s) atau retensi (s.d. 42%) → masalah distribusi akun, bukan isi. Diagnosa butuh TikTok Studio + unggahan manual dari aplikasi (aksi Ari).
- **YouTube = lantai stabil ±1.000–2.200/video**, naik di "benda sehari-hari / tempat nyata" (air-laut 2.258, kapal 2.198, kaca start tercepat). Kasus macet tunggal: wa (9), ulat (4). Konversi subscriber rendah (±0,35–0,7/1.000 views) → identitas channel (deskripsi Inggris, negara US) belum diperbaiki.
- **Instagram biner:** ±1.300–2.200 untuk tempat/proyek mustahil & limbah akrab (copenhill, air-laut, hp, asap, air-ink, ulat, ampas) vs ±140–470 untuk kotoran/cairan tubuh/serangga menjijikkan (bio-bus, lalat, kopi-gajah, keringat) dan konsep tak terlihat (co2). Retensi IG tinggi tidak menjamin distribusi (keringat 54%, kapal 50%). 5 Des: jalan-plastik (limbah akrab tapi proyek jauh) IG 218 → yang menang adalah **benda/zat kelihatan berubah** (kaca, ampas, ulat; 6 Des: bakteri-minyak IG 1.103 di ±13,5 j), bukan proyek/tempat jauh (jalan-plastik 315, kapal 341).
- **Konsep tak terlihat kalah** (co2, gps, wa); benda yang bisa dipegang/dilihat menang di YT & IG.
- **Komentar:** CTA biner memancing komentar TT hanya di 11–21 Nov; 0 komentar TT/IG sejak 22 Nov. First comment Buffer = fitur berbayar → pin komentar hanya manual.

## Platform (rata-rata terkini)
- 6 Des: 7 video 28 Nov–4 Des rata-rata TT 143 (2,8×) · YT 1.322 tanpa ulat (9,7×) · IG 855 (23,8×); ret. TT 27,1%, IG 46,3%. Komentar 7 hari: TT 1, YT 0, IG 0. YT +2 sub / +2.494 views (0,80/1.000).
- 5 Des: 7 video 27 Nov–3 Des (jalan-plastik belum matang) rata-rata TT 137 (2,6×) · YT 1.359 tanpa ulat (10,0×) · IG 729 (20,2×); ret. TT 25,9%, IG 48,0%. Komentar 7 hari: TT 1, YT 2, IG 0.
- 4 Des: 7 video 26 Nov–2 Des rata-rata TT 134 (2,6×) · YT 1.385 tanpa ulat (10,2×) · IG 900 (25,0×); ret. TT 27,0%, IG 48,7%. YT +1.186 views/24 jam, 0 subscriber baru.
- 3 Des: 6 video matang (air-ink 26 Nov → ampas 1 Des) rata-rata TT 137 (2,6×) · YT 1.399 tanpa ulat / 1.167 dengan ulat (8,6–10,3×) · IG 839 (23,3×); ret. TT 26,7%, IG 45,2%.
- 28 Nov: rata-rata maskot (17 video wa → air-ink) TT 355 (6,8×) · YT 1.249 (9,2×) · IG 899 (25,0×); ret. TT 19,9%, IG 37,9%.
- 16 Nov: minggu 9–15 vs 2–8 Nov total views 5,1× (TT 4,4× · YT 3,1× · IG 17,1×).
- Error distribusi: IG 14 & 15 Nov (audio 96 kHz → fix 48 kHz), TT 1 Des (Buffer "unknown error", video tetap tayang), YT tertahan wa 10 Nov & ulat 30 Nov.
- Push git dari run analitik terjadwal ditolak sejak 23 Nov (repo tidak ada di task) → laporan diunggah via konektor GitHub.

## Eksperimen (ringkas)
| Mulai | Eksperimen | Metrik sukses | Status |
|---|---|---|---|
| 10 Nov | Seri "Dibongkar" + maskot keluarga 3D, 85–115 s (keputusan Ari) | ret. TT ≥ 25%, TT ≥ 190 | berjalan; ret. TT ✔ (26,7% di 6 video), views TT ✘ (137) |
| 11–16 Nov | CTA tebakan → CTA biner | ≥ 3 komentar/video | sebagian 11–21 Nov; 0 sejak 22 Nov |
| 17–23 Nov | Uji durasi pendek (botol 88,6 s, panas 76 s, hp, asap, bio-bus) | ret. TT ≥ 25% & avg ≥ 19 s | **gagal** — durasi bukan tuas TT |
| 24 Nov | Baris 1 "Judul?!" 3 video | TT ≥ 500 | **gagal** (118) — caption bukan tuas TT |
| 27 Nov | IG kotoran vs non-kotoran (aturan maks. 1 per 3 video) | IG non ≥ 3× kotoran | **terkonfirmasi** (4,5×); dipersempit 2 Des (ulat/ampas limbah akrab menang) |
| 28 Nov | Video jawaban komentar (minyak-goreng-sawit) | ≥ 2 komentar dlm 48 jam | **gagal** (0) |
| 28 Nov–3 Des | Urut ulang antrean P2 ke tempat/benda kelihatan & topik Indonesia sehari-hari (vidIQ outlier) | rata-rata IG ≥ 1.000 & YT ≥ 1.200–1.300 | dieksekusi; tayang setelah stok Buffer (s.d. 12 Des) |
| 30 Nov | Diagnosa TikTok: Studio + 1 unggahan manual | unggahan manual ≥ 400 views | menunggu Ari |
| 2 Des | Detektor distribusi macet tiap run | tiap kegagalan terdeteksi ≤ 24 jam | berjalan (ulat YT, ampas TT terdeteksi) |
| 4 Des | jalan-tol-udara ke belakang etle-plat (paket-besok-sampai naik ke posisi 4) | paket IG ≥ 1.000 & YT ≥ 1.300 | dieksekusi |
| 4 Des | Jatah kredit vidIQ ±10/hari (TT harian, IG/YT selang-seling) | kredit cukup s.d. reset 26 Des untuk TT harian | berjalan |
| 5 Des | Cek following TikTok (967 > 659 followers) — dugaan distribusi | video TT ≥ 300 views | menunggu Ari |
| 5 Des | Urut ulang 6 topik `[ ]` (benda dulu, konsep belakang) | kapsul-usus IG ≥ 1.000 | dieksekusi |
| 6 Des | Uji alami 5 topik kotoran/tubuh beruntun 6–10 Des (prediksi IG < 500 vs 1.087) | IG rata-rata 6–10 Des | berjalan; vonis 11 Des |
| 26 Nov | Perbaiki identitas channel (deskripsi/negara YT, bio TT/IG, playlist) | subscriber YT/1.000 views > 0,7 | menunggu Ari (3 Des: belum) |

## Syarat naik ke 2 video/hari (dicek tiap Senin)
(a) views format baru ≥ 2× baseline di ≥ 2 platform · (b) retensi TT rata-rata ≥ 30% · (c) tidak ada run produksi gagal/QC dilewati/post error minggu itu.
- Review 16 Nov, 23 Nov, 30 Nov (digabung 1 Des) → **TETAP 1 video/hari** (a ✔ sejak 13 Nov; b ✘ 19–23%; c ✘ produksi lewat chat Ari, run otomatis tertahan 10/13/15 Nov, IG error 14–15 Nov).
- Status 6 Des: tidak berubah (b ✘ 27,1%; c ✘ post error lama masih di Buffer). Review: Senin 7 Des.
- Status 5 Des: tidak berubah (b ✘ 25,9%; c ✘ post error lama masih di Buffer).
- Status 4 Des: tidak berubah (b ✘ 27,0%; c ✘ post error lama masih di Buffer). Review: Senin 7 Des.
- Status 3 Des: (a) ✔ TT 2,6×, YT 8,6×, IG 23,3× (6 video matang) · (b) ✘ ret. TT 26,7% · (c) ✘ post TT 1 Des error di Buffer → tetap 1/hari. Review berikutnya: Senin 7 Des.
