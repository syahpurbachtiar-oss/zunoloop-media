# Strategi pertumbuhan ZunoLoop (dokumen hidup)

_Dibuat 26 Nov 2026. Terakhir: 12 Des 2026. Dipadatkan 8 Des; tabel & log lengkap 26 Nov–6 Des ada di git history (commit f611d48)._

## Wewenang (keputusan Ari, 26 Nov 2026)
Ari menyerahkan keputusan strategi untuk menaikkan followers, komentar, like ke Claude: **langsung dieksekusi**, dicatat di sini dan di laporan harian.
**Tidak boleh diubah:** format video (durasi 85–115 s, maskot 3D, gaya visual/naskah, pipeline, kit) dan semua yang diatur `PLAYBOOK.md` (termasuk jam tayang 19:30 WIB, format judul/caption/CTA, metadata Buffer). `PLAYBOOK.md` tidak disentuh.
**Boleh langsung:** urutan antrean `topics.md` (tanpa menghapus topik / mengubah `[-]`), dokumen strategi & analitik, eksperimen di luar PLAYBOOK lewat alat yang ada, daftar aksi manual Ari.

## Batas alat
- Buffer gratis: first comment ditolak; tidak ada followers, sumber trafik, kurva retensi. Balas/pin komentar, live, duet: manual.
- vidIQ 150 kredit/bulan, **habis 8 Des (0), reset 26 Des**; dipakai juga chat lain. Channel YouTube & akun sosial belum terhubung di vidIQ (cek 12 Des: `vidiq_user_channels` kosong).
- **Supermetrics YouTube (YT2):** trial habis 10 Des; masih ada 1 kueri AI gratis per hari (dipakai untuk subscriber). IG belum terhubung.
- `git clone/push` dari scheduled task gagal (token GH tidak valid) → baca & unggah via konektor GitHub.
- Metrik YT di Buffer kadang basi > 24 jam.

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
| 5 Des | Cek following TikTok 968 > followers 658 (dugaan) | distribusi macet | video TT ≥ 300 views | 1 video tercapai (kertas-gajah 410); belum berulang |
| 11 Des | Aturan antrean IG: makhluk/benda kelihatan yang berubah/bertindak dulu; proses pabrik/fasilitas abstrak belakang | uji 6–10 Des | 5 video berikutnya yang lolos aturan: IG ≥ 1.000 | dieksekusi; 12 Des: terkonfirmasi lagi (kelihatan 1.634 vs abstrak ±165) |
| **12 Des** | **Prediksi tertulis IG 7 Short P2 (12–18 Des)**: ≥ 1.000 lift-tidak-jatuh, jakarta-pompa · 500–1.000 pesawat-kabut, tsunami-buoy · < 500 listrik-jam-7, handover-kereta, youtube-cdn | uji aturan di luar sampel tanpa ubah Buffer | ≥ 5/7 tepat kelompok (IG ±48 j) | **dieksekusi**; vonis ±20 Des |
| 11 Des | Usulan P1 "medis dari hal jijik" (lintah, bisa ular, feses, lendir siput) di `usulan-topik-part2.md` | belatung IG 3.058, 20 share, 20 save | share IG ≥ 10 per video | dieksekusi (usulan); menunggu Ari salin ke topics.md |
| 2 Des | Detektor distribusi macet (post error; YT < 50 pada ≥ 24 jam; video tak muncul di profil) | ulat YT, ampas TT | terdeteksi ≤ 24 jam | berjalan; tidak ada kasus baru 12 Des |
| 1 Des | Followers harian di `followers.csv` | lacak target 1.000 | terisi tiap run | YT via Supermetrics harian; TT/IG terhenti s.d. 26 Des |
| 7 Des | Part 2 benda rumah tangga (`usulan-topik-part2.md`) | antrean habis | 4 video pertama IG ≥ 1.500 & YT ≥ 1.300 | **mendesak**: topics.md 1 baris `[ ]`; stok Buffer Short s.d. 18 Des |
| 8 Des | Pantau durasi vs subscriber YT | ≥ 85 s: 1,01 sub/1.000 views vs 0,28 (n=13/12) | YT ≥ 1.300 & sub/1.000 ≥ 0,8 di 5 video ≥ 85 s | berjalan; sub per video tak bisa dicek tanpa vidIQ YT |

Selesai/dihentikan: "Judul?!" (gagal) · jawaban komentar (gagal) · usulan pecah 5–10 Des (tidak dijalankan) · maks. 1 topik kotoran/tubuh per 3 video — dicabut 11 Des.

## Aksi manual Ari
1. **Salin ≥ 7 baris `usulan-topik-part2.md` ke `topics.md` (mulai P1 medis) sebelum produksi Short berikutnya.**
2. IG belatung: balas 2 komentar, pin komentar tebakan, bagikan ke Story.
3. Sambungkan channel YouTube di vidIQ.
4. Chat produksi: kembali ke durasi 85–115 s.
5. TikTok: screenshot Studio "Sumber lalu lintas" (kertas-gajah) + 1 unggahan langsung dari aplikasi; ganti bio.
6. ±5 menit setelah 19:30: komentar tebakan + pin di TikTok & IG; balas komentar 1 jam pertama.

## Log eksekusi
- 26 Nov–6 Des: lihat git history (f611d48).
- 7 Des: review #4, tetap 1/hari; usulan Part 2; topics.md & Buffer tidak diubah.
- 8 Des: aturan kotoran dibekukan; pantau durasi vs subscriber; Supermetrics YT dipakai pertama kali; vidIQ 5 → 0.
- 9–10 Des: tidak ada laporan (run tidak tersimpan).
- 11 Des: aturan kotoran dicabut; aturan antrean IG "kelihatan bertindak vs abstrak"; usulan Part 2 diurutkan ulang + 4 topik P1 medis; topics.md (1 baris) & Buffer tidak diubah.
- 12 Des: belatung jadi rekor IG (3.058, 20 share/20 save); prediksi tertulis IG untuk 7 Short P2 12–18 Des; topics.md (1 baris) & Buffer tidak diubah.
