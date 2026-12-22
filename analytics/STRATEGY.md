# Strategi pertumbuhan ZunoLoop (dokumen hidup)

_Dibuat 26 Nov 2026. Terakhir: 22 Des 2026. Dipadatkan 8 Des; tabel & log lengkap 26 Nov–6 Des ada di git history (commit f611d48)._

## Wewenang (keputusan Ari, 26 Nov 2026)
Ari menyerahkan keputusan strategi untuk menaikkan followers, komentar, like ke Claude: **langsung dieksekusi**, dicatat di sini dan di laporan harian.
**Tidak boleh diubah:** format video (durasi 85–115 s, maskot 3D, gaya visual/naskah, pipeline, kit) dan semua yang diatur `PLAYBOOK.md` (termasuk jam tayang 19:30 WIB, format judul/caption/CTA, metadata Buffer). `PLAYBOOK.md` tidak disentuh.
**Boleh langsung:** urutan antrean `topics.md` (tanpa menghapus topik / mengubah `[-]`), dokumen strategi & analitik, eksperimen di luar PLAYBOOK lewat alat yang ada, daftar aksi manual Ari.

## Batas alat
- Buffer gratis: first comment ditolak; tidak ada followers, sumber trafik, kurva retensi. Balas/pin komentar, live, duet: manual.
- vidIQ 150 kredit/bulan, **habis 8 Des (0), reset 26 Des**; dipakai juga chat lain. Channel YouTube & akun sosial belum terhubung di vidIQ (cek 13 Des: `vidiq_user_channels` kosong).
- **Supermetrics YouTube (YT2):** trial habis 10 Des; masih ada 1 kueri AI gratis per hari (dipakai untuk subscriber). IG belum terhubung.
- `git push` dari scheduled task: 14 Des berhasil langsung (sebelumnya ditolak proxy → konektor GitHub).
- Metrik YT di Buffer kadang basi > 24 jam.
- **YouTube: maks 1 posting/hari** (Buffer error "daily posting limit" 16 Des: long-bekas & handover Short gagal; 10 & 13 Des dua posting masih lolos). **20 Des: lebih tepat jeda ±24 j** — long-jorok 19 Des 17:00 ditolak walau satu-satunya posting YT hari itu (21,5 j setelah Short 18 Des).

## Aturan audiens
Ringkasan pola minat penonton + skor topik + rencana followers: `analytics/ATURAN-AUDIENS.md` (21 Des, dari 182 posting).

## Profil
- YouTube: https://www.youtube.com/@zuno-loop (UC1e3a5QkjTFIEiN0x1FyrgA)
- Instagram: https://www.instagram.com/zunoloop
- TikTok: https://www.tiktok.com/@zunoloop
- Pengambilan web: IG & TikTok ditolak robots.txt; YouTube hanya stub.

## Identitas channel (temuan 26 Nov, teks siap tempel)
Deskripsi/kata kunci YouTube masih konsep lama berbahasa Inggris (benda bicara/komedi).
- **YouTube Studio → Kustomisasi → Deskripsi:** "Hal jijik & sampah yang ternyata berguna, dibongkar pakai animasi 3D. Video baru tiap hari jam 19:30 WIB. Subscribe biar nggak ketinggalan!"
- **YouTube → Setelan → Channel → Kata kunci:** cara kerja, animasi 3d, daur ulang, sains, fakta unik, dari jijik jadi berguna, edukasi, teknologi, lingkungan
- **TikTok & IG bio:** "Hal jijik ternyata berguna 🔬 Animasi 3D tiap hari 19:30 WIB. Follow biar nggak ketinggalan!"
- **Playlist YouTube** "Dari Jijik Jadi Berguna" berisi video maskot (11 Nov →), sematkan di beranda.

## Strategi aktif
| Mulai | Strategi | Alasan | Metrik sukses | Status |
|---|---|---|---|---|
| 26 Nov | Perbaiki identitas channel | deskripsi lama | sub YT/1.000 views naik dalam 7 hari | menunggu Ari; 8 Des: ganti negara diturunkan prioritasnya (±96% penonton sudah Indonesia) |
| 30 Nov | Diagnosa TikTok: Studio + 1 unggahan manual dari aplikasi | TT ±115–190 beruntun | unggahan manual ≥ 400 views ±24 jam | menunggu Ari; 12 Des: belatung (rekor IG 3.058) hanya 158 di TT → makin jelas masalah akun, bukan topik |
| 5 Des | Cek following TikTok 968 > followers 658 (dugaan) | distribusi macet | video TT ≥ 300 views | 14 Des: **2 video tercapai** (kertas-gajah 421, pesawat-kabut 411/31 like); keduanya naik di hari ke-2 |
| 11 Des | Aturan antrean IG: makhluk/benda kelihatan yang berubah/bertindak dulu; proses pabrik/fasilitas abstrak belakang | uji 6–10 Des | 5 video berikutnya yang lolos aturan: IG ≥ 1.000 | dieksekusi; 12 Des: terkonfirmasi lagi (kelihatan 1.634 vs abstrak ±165) |
| **12 Des** | **Prediksi tertulis IG 7 Short P2 (12–18 Des)**: ≥ 1.000 lift-tidak-jatuh, jakarta-pompa · 500–1.000 pesawat-kabut, tsunami-buoy · < 500 listrik-jam-7, handover-kereta, youtube-cdn | uji aturan di luar sampel tanpa ubah Buffer | ≥ 5/7 tepat kelompok (IG ±48 j) | dieksekusi; 13 Des: pesawat-kabut 983 dalam ±5,6 j → meleset ke atas (kendaraan kelihatan bergerak = "kelihatan"); vonis ±20 Des; 14 Des: lift 1.220 dalam ±4,6 j = tepat → skor sementara 1/2; 15 Des: listrik 126 dalam ±3,6 j (prediksi < 500, kemungkinan tepat) → 2/3; **16 Des: listrik 568 (±27 j) → meleset ke atas; skor 1 tepat / 2 meleset ke atas**; batas abstrak < 500 terlalu rendah untuk topik kota/infrastruktur; **19 Des: SELESAI — GAGAL (tepat: lift; meleset: pesawat, tsunami, listrik, handover 1.241) → diganti prediksi IG v2** |
| **13 Des** | **Pantau video panjang YT** | long-sampah 17 views ±39 j vs Short ±1.100 | `long-tak-kelihatan` ≥ 100 views dalam 72 j | 14 Des: long-sampah 26 views ±79 j = **gagal**; long-tak-kelihatan dinilai 16 Des 17:00 WIB; bila juga < 100 → sarankan slot long dialihkan ke Short; **15 Des: long-tak-kelihatan 1 view ±22 j = vonis dini gagal** (cek Studio oleh Ari); long-bekas 16 Des jadi uji terakhir; 16 Des: long-tak-kelihatan 2 views ±48 j; **17 Des: SELESAI — gagal 2/2 (2 views ±75 j); long-bekas error (batas harian YT) → rekomendasi ke Ari: hentikan slot long selama batas 1 posting YT/hari** |
| 11 Des | Usulan P1 "medis dari hal jijik" (lintah, bisa ular, feses, lendir siput) di `usulan-topik-part2.md` | belatung IG 3.058, 20 share, 20 save | share IG ≥ 10 per video | 13 Des: Ari mengisi topics.md (30 topik, P1/P2 berselang, termasuk lintah, darah-biru, kulit-nila, bisa-ular) → selesai |
| **14 Des** | **Prediksi IG seluruh antrean tayang 20 Des–11 Jan** (23 Short, 3 kelompok; tabel di `2026-12-14.md`) | stok produksi ±4 minggu; 26–30 Des = 5 video abstrak beruntun | ≥ 70% tepat kelompok (IG ±48 j); Ari menyelipkan video makhluk/medis di 25–30 Des | dieksekusi; usulan urutan tayang dikirim ke Ari (antre-buffer = wewenang produksi) |
| **15 Des** | **Prediksi tertulis TikTok 15–21 Des**: ≥ 300 jakarta-pompa, eskalator, mrt-presisi · < 250 tsunami-buoy, handover-kereta, youtube-cdn | 3/9 video sejak 6 Des ≥ 400, semuanya kelihatan bergerak; 3 abstrak 151–168 | ≥ 2/3 kelihatan ≥ 300 **dan** 3/3 abstrak < 250 (TT ±72 j) → aturan dipakai untuk usulan urutan tayang demi target 1.000 followers TT | 16 Des: listrik 178 mendukung; **17 Des: DIHENTIKAN — tsunami (abstrak) 462 ≥ 250 → syarat 3/3 gagal**; diganti hipotesis "taruhan bahaya" |
| **16 Des** | **Sinyal dini IG**: views IG di pengukuran pertama ±3–6 j → ≥ 800 = kelompok ≥ 1.000; 150–400 = 400–1.000 (abstrak kota) atau < 300 (pabrik/sampah); < 150 = < 300 | lift 1.220→1.285, pesawat 983→1.177, listrik 126→568, qris/popok/gas ±150–180 sejak awal | ≥ 5/7 Short berikutnya (tsunami s.d. mrt-presisi) tepat kelompok ±48 j → vonis harian 1 hari lebih cepat + tanda kapan aksi manual IG (pin/Story) layak | dieksekusi; tsunami 181 ±2,6 j → perkiraan 400–1.000; 17 Des: tsunami 290 ±26 j (kemungkinan meleset ke bawah, vonis 48 j); handover 261 dalam ±1,5 j → perkiraan 400–1.000; pertimbangkan normalisasi per jam; **19 Des: DIHENTIKAN — 0/2 (tsunami → 290, handover 261 → 1.241); per jam pun tidak urut** |
| 2 Des | Detektor distribusi macet (post error; YT < 50 pada ≥ 24 jam; video tak muncul di profil; **17 Des: + konflik slot YouTube > 1 posting/hari**) | ulat YT, ampas TT | terdeteksi ≤ 24 jam | 15 Des: qris ditutup; long-tak-kelihatan; **17 Des: 2 error YT 16 Des terdeteksi ±12 j; konflik 19 Des (long-jorok + burung-kabel-pln) ditandai sebelum terjadi**; 19 Des: konflik masih ada pagi hari → PushNotification ke Ari; 22–27 Des aman (produksi menggeser Short YT) |
| **17 Des** | **Prediksi tertulis TikTok "taruhan bahaya" 17–24 Des**: ≥ 400 jakarta-pompa, burung-kabel-pln · < 250 handover-kereta, youtube-cdn, kontainer-pelabuhan | P2: pesawat/lift/tsunami (selamat dari bahaya) 421–469 vs qris/listrik 151–178; semua naik di hari ke-2 | ≥ 4/5 tepat (TT ±72 j) → dipakai untuk urutan/hook demi 1.000 followers TT | dieksekusi; handover 48 ±4,7 j; **19 Des: handover 485 → meleset 1/5; tidak dipakai untuk urutan, vonis ±25 Des**; **21 Des: 3 tepat (cdn, jakarta, burung 449) / 1 meleset; penentu kontainer < 250 (23 Des)** |
| **19 Des** | **TT lantai ≥ 400**: dari 5 Short berikutnya yang matang (youtube-cdn, jakarta-pompa, burung-kabel-pln, eskalator, mrt-presisi) ≥ 4 capai ≥ 400 TT dalam 72 j | 4/5 Short 12–16 Des 424–485 lintas topik; jakarta 194 dalam ±2,8 j | ≥ 4/5 → TT pulih di level akun; fokus pindah ke konversi follow + followers/1.000 views TT (vidIQ 26 Des) | dieksekusi; **20 Des: jakarta 525 ✔ (±26 j), youtube-cdn 193 ±50 j (≈✘) → 1/2; sisa 3 harus ≥ 400**; **21 Des: burung 449 ✔ (±25 j) → 2/3; eskalator & mrt keduanya harus ≥ 400 (vonis 24 Des)**; **22 Des: burung 545 ✔, eskalator 481 ✔ (±34 j) → 3/4; MRT 253 dalam ±10 j, harus ≥ 400 sebelum 24 Des 19:30** |
| **20 Des** | **Prediksi "jeda 24 jam YouTube"**: long 22 Des 17:00 & long 26 Des 17:00 error (21,5 j setelah Short); Short 23, 24, 25, 27 Des lolos | 3/3 error sejak 16 Des < 24 j setelah unggahan sukses; 19 Des long ditolak sebagai satu-satunya posting YT hari itu | 6/6 tepat → usulkan aturan jarak ≥ 25 j antar-posting YT ke chat produksi (`antre-buffer.md`) | dieksekusi; 21 Des: eskalator 20 Des lolos (48 j); MRT 21 Des tepat 24 j (kasus 18 Des lolos) diamati; uji pertama long 22 Des 17:00; **22 Des: MRT YT lolos (24 j); long 22 Des 17:00 masih terjadwal pukul 07:00 → vonis 23 Des** |
| **20 Des** | **topics.md: `ginjal-babi` dinaikkan ke posisi ke-2 `[ ]`** (setelah lalat-mandul) | sudut medis = satu-satunya pemicu share/save IG (belatung 20/22); IG v2 orang terancam | IG ≥ 1.000 & share ≥ 5 saat tayang (±27 Jan) | dieksekusi |
| **19 Des** | **Prediksi IG v2 "orang/makhluk terbawa atau terancam"** (IG ±48 j): ≥ 1.000 burung-kabel-pln, eskalator, mrt-presisi · < 500 flush-gedung-50, kontainer-pelabuhan, paket-sortir, etoll-tanpa-baterai | P2: lift 1.285, kereta 1.241, pesawat 1.177 vs listrik 570, pelampung 290, server 225, qris 155 | ≥ 5/7 tepat → dipakai untuk usulan urutan tayang ke chat produksi | dieksekusi; **21 Des: burung 264 ±22 j (prediksi ≥ 1.000) → kemungkinan ✘; burung diam di kabel ≠ terancam di 3 detik pertama; bila eskalator/mrt juga ✘ → hentikan 24 Des**; **22 Des: DIHENTIKAN — burung 276 ✘, eskalator 249 (±26 j) ✘; semua Short infrastruktur sejak 17 Des IG ±230–400 apa pun kontennya → diganti prediksi IG per kelompok** |
| **22 Des** | **Prediksi IG per kelompok, 22 Des–28 Jan (38 Short)**: infrastruktur/kota/rumah tangga (17: flush-gedung-50 s.d. transfer-antarbank, tanpa darah-donor & kapsul-usus) median < 600 & ≤ 3/17 ≥ 1.000 · makhluk/medis/tubuh (21: darah-donor, kapsul-usus, lintah-medis s.d. telur-vaksin-flu) median ≥ 1.000; IG ±48 j, berlaku apa pun tanggal tayang | IG 14–20 Des −59% (median 290) saat 7 infrastruktur beruntun; belatung/kentut/lift/handover ≥ 1.000 | keduanya benar → usulkan selang-seling 1:1 infra–makhluk/medis (stok Feb & topics.md); makhluk/medis juga < 1.000 → masalah level akun, fokus aksi manual IG | dieksekusi |
| **21 Des** | **topics.md: 5 berikutnya diurutkan ulang dengan skor audiens** → ginjal-babi, lalat-mandul, telur-vaksin-flu, lebah-pagar-gajah, katak-tes-hamil (lalu kambing-laba-laba, ice-stupa) | review #6: IG −56% saat 6 infrastruktur beruntun; share hanya dari medis/tubuh; TT memilih bahaya fisik; vidIQ tren tidak tersedia (0 kredit) | dari 5 video ini ≥ 3 IG ≥ 1.000 **dan** ≥ 3 TT ≥ 400 (tayang ±26 Jan–1 Feb) | dieksekusi; **22 Des: produksi membuat lalat-mandul, lebah-pagar-gajah, telur-vaksin-flu (antre 26–28 Jan) dan melewati ginjal-babi tanpa catatan; ginjal-babi tetap teratas** |
| **21 Des** | **Usulan 6 topik berskor 3** (3 P1 medis: serum-darah-kuda, penisilin-jamur-roti, ludah-kelelawar-vampir; 3 P2 bahaya+penumpang: pesawat-kena-petir, airbag-30-milidetik, kereta-rem-gempa) di `usulan-topik-part2.md` | antrean `[ ]` 14 baris; P1 tinggal transplantasi-feses | keputusan Ari/produksi; saat tayang IG ≥ 1.000 & TT ≥ 400 | menunggu Ari |
| 1 Des | Followers harian di `followers.csv` | lacak target 1.000 | terisi tiap run | YT via Supermetrics harian (22 Des: 51, nilai 19 Des); TT/IG terhenti s.d. 26 Des |
| 7 Des | Part 2 benda rumah tangga (`usulan-topik-part2.md`) | antrean habis | 4 video pertama IG ≥ 1.500 & YT ≥ 1.300 | 14 Des: topics.md 28 baris `[ ]`; Buffer s.d. 21 Des, antre-buffer s.d. 11 Jan 2027 → Part 2 baru tidak perlu |
| 8 Des | Pantau durasi vs subscriber YT | ≥ 85 s: 1,01 sub/1.000 views vs 0,28 (n=13/12) | YT ≥ 1.300 & sub/1.000 ≥ 0,8 di 5 video ≥ 85 s | berjalan; 15 Des: kanal ±1,0 sub/1.000 (41 → 47, 8–14 Des) walau Short 60–69 s → durasi bukan satu-satunya faktor; **16 Des: Supermetrics merevisi deret (9 Des 46 → 15 Des 49) → ±0,5 sub/1.000; koreksi** |

Selesai/dihentikan: "Judul?!" (gagal) · jawaban komentar (gagal) · usulan pecah 5–10 Des (tidak dijalankan) · maks. 1 topik kotoran/tubuh per 3 video — dicabut 11 Des.

## Aksi manual Ari
000000. **(22 Des)** Sebelum 17:00 WIB: long YT 22 Des (& 26 Des) masih terjadwal 21,5 j setelah Short → draft/geser. Balas & sematkan 2 komentar YT eskalator. Chat produksi: tukar lintah-medis & nyamuk-wolbachia (10–11 Jan) dengan maps-macet & jam-hp-atom (29–30 Des); tanyakan kenapa ginjal-babi dilewati.
00000. **(21 Des, sebelum 22 Des 17:00 WIB)** Buffer YouTube: long 22 Des 17:00 (dan 26 Des 17:00) masih terjadwal 21,5 j setelah Short → draft atau geser ≥ 25 j; jadwalkan ulang handover-kereta YT. Review #6: frekuensi TETAP 1/hari.
0000. **(20 Des)** Buffer YouTube: long-jorok 19 Des ERROR (batas jeda ±24 j). Putuskan slot long: draft-kan long 22 & 26 Des (diprediksi error) atau geser ≥ 25 j dari posting YT sebelum & sesudahnya; jangan taruh long-belanja di 28 Des (burung YT 28 Des 19:30); jadwalkan ulang handover-kereta YT.
000. **(19 Des, sebelum 17:00 WIB)** Buffer: konflik YouTube 19 Des MASIH ADA (long-jorok 17:00 + burung-kabel-pln 19:30) → pindahkan long-jorok ke hari tanpa YT (mis. 28 Des) atau draft.
00. **(17 Des, mendesak)** Buffer: 19 Des ada 2 posting YouTube (long-jorok 17:00 + burung-kabel-pln 19:30) → pindah/batalkan long-jorok; jadwalkan ulang handover-kereta YT (error 16 Des); cek penyebab batas harian (verifikasi telepon youtube.com/verify?) + putuskan slot video panjang (2/2 gagal).
0a. **(15 Des)** YouTube Studio: cek long-tak-kelihatan (1 view ±22 j) — publik/terproses/dibatasi? + sumber trafik video panjang.
0. **(14 Des)** Chat produksi: majukan lintah-medis & nyamuk-wolbachia (+ darah-donor/jalan-tol-udara) ke 25–30 Des, tukar dengan etle/xray/parabola/maps-macet/jam-hp-atom (5 abstrak beruntun).
1. ~~Salin topik ke topics.md~~ — selesai 13 Des.
2. IG belatung & pesawat-kabut: balas/pin komentar tebakan, bagikan belatung ke Story.
3. Sambungkan channel YouTube di vidIQ.
4. Chat produksi: kembali ke durasi 85–115 s.
5. TikTok: screenshot Studio "Sumber lalu lintas" (kertas-gajah & pesawat-kabut) + 1 unggahan langsung dari aplikasi; ganti bio.
6. ±5 menit setelah 19:30: komentar tebakan + pin di TikTok & IG; balas komentar 1 jam pertama.
7. ~~Izinkan repo untuk scheduled task~~ — push langsung berhasil 14 Des.

## Log eksekusi
- 26 Nov–6 Des: lihat git history (f611d48).
- 7 Des: review #4, tetap 1/hari; usulan Part 2; topics.md & Buffer tidak diubah.
- 8 Des: aturan kotoran dibekukan; pantau durasi vs subscriber; Supermetrics YT dipakai pertama kali; vidIQ 5 → 0.
- 9–10 Des: tidak ada laporan (run tidak tersimpan).
- 11 Des: aturan kotoran dicabut; aturan antrean IG "kelihatan bertindak vs abstrak"; usulan Part 2 diurutkan ulang + 4 topik P1 medis; topics.md (1 baris) & Buffer tidak diubah.
- 12 Des: belatung jadi rekor IG (3.058, 20 share/20 save); prediksi tertulis IG untuk 7 Short P2 12–18 Des; topics.md (1 baris) & Buffer tidak diubah.
- 14 Des: review #5 — tetap 1/hari (b ✘ 22,6%, c ✘ produksi 12 Des tertunda); pesawat-kabut TT 411 (video TT ke-2 ≥ 300); lift IG 1.220 (prediksi tepat); long-sampah gagal metrik; strategi baru: prediksi IG 23 Short antrean + usulan selip makhluk/medis di 25–30 Des; YT 45 sub. topics.md & Buffer tidak diubah.
- 13 Des: topics.md diisi Ari (29 `[ ]`, tidak diurutkan ulang — urutan baru Ari sejalan data); pesawat-kabut IG 983 dalam ±5,6 j (prediksi meleset ke atas); strategi baru: pantau video panjang YT; YT 44 sub. Buffer tidak diubah.
- 16 Des: listrik-jam-7 naik hari ke-2 (IG 568, TT 178, YT 1.349) → prediksi IG meleset ke atas (skor P2 1/3); strategi baru: sinyal dini IG; deret subscriber YT direvisi (49; ±0,5 sub/1.000 views); web profil TT/IG gagal diakses. topics.md & Buffer tidak diubah.
- 17 Des: 2 error YouTube 16 Des (batas harian; handover Short & long-bekas) → PushNotification; konflik 19 Des ditandai; prediksi TT "kelihatan vs abstrak" dihentikan (tsunami 462), diganti prediksi "taruhan bahaya" 17–24 Des; vonis video panjang gagal 2/2; YT 49 sub; 7 Short TT 286 (5,5×). topics.md & Buffer tidak diubah.
- 15 Des: lift-tidak-jatuh TT 464 (video TT ke-3 ≥ 400 sejak 6 Des) & retensi IG rekor 82%; strategi baru: prediksi tertulis TikTok 15–21 Des (kelihatan bergerak vs abstrak); long-tak-kelihatan 1 view ±22 j (vonis dini gagal); qris YT anomali ditutup; YT 47 sub. topics.md & Buffer tidak diubah.
- 19 Des: TT 5 Short matang 12–16 Des rata-rata 406 (7,8×; +153% vs pekan sebelumnya); handover TT 485 & IG 1.241 (keduanya prediksi rendah). Dihentikan: prediksi IG 12 Des (gagal) & sinyal dini IG (0/2). Baru: TT lantai ≥ 400 & prediksi IG v2. Konflik YT 19 Des masih ada → PushNotification. YT 50 sub (±0,7/1.000). topics.md & Buffer tidak diubah.
- 20 Des: error YT baru (long-jorok 19 Des, satu-satunya posting YT hari itu) → batas = jeda ±24 j → PushNotification + prediksi "jeda 24 jam" (long 22 & 26 Des). jakarta-pompa TT 525 ±26 j (rekor seri P2); 7 Short 12–18 Des TT 394 (+105%), YT 1.314 (+24%), IG 736 (−35%). topics.md: ginjal-babi naik ke posisi ke-2 `[ ]`. YT 50 sub (±0,9/1.000). Buffer tidak diubah.
- 21 Des: review #6 — tetap 1/hari (a ✔, b ✘ 20,8%, c ✘ 3 error YT). TT 14–19 Des 390 (+59%, 4/6 ≥ 400), IG 498 (−56%), YT 1.364/Short (+26%) tetapi total −28% (2 slot hilang). burung TT 449 ✔ lantai (2/3), IG 264 (v2 kemungkinan ✘). topics.md: 5 berikutnya diurutkan ulang (ginjal-babi ke-1). Usulan 6 topik berskor 3. YT 50 sub (±0,5/1.000). Buffer tidak diubah.
- 22 Des: tidak ada error; IG MRT terbit 22:03 (shareNow, ±2,5 j terlambat). TT 7 Short 14–20 Des 419 (+69%, 5/7 ≥ 400), IG 464 (−59%), YT 1.331/Short. TT lantai 3/4. Dihentikan: prediksi IG v2. Baru: prediksi IG per kelompok 22 Des–28 Jan. Produksi melewati ginjal-babi. YT 51 sub (±0,9/1.000). topics.md & Buffer tidak diubah.
