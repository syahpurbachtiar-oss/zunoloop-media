# Strategi pertumbuhan ZunoLoop (dokumen hidup)

_Dibuat 26 Nov 2026. Diperbarui oleh run analitik harian (07:05 WIB). Terakhir: 3 Des 2026._

## Wewenang (keputusan Ari, 26 Nov 2026)
Ari menyerahkan keputusan strategi untuk menaikkan followers, komentar, like/love ke Claude: **langsung dieksekusi**, dicatat di sini dan di laporan harian.
**Tidak boleh diubah:** format video (durasi 85–115 s, maskot 3D, gaya visual/naskah, pipeline, kit) dan semua yang diatur `PLAYBOOK.md` (termasuk jam tayang 19:30 WIB, format judul/caption/CTA, metadata Buffer). `PLAYBOOK.md` tidak disentuh.
**Boleh dieksekusi langsung:** urutan antrean di `topics.md` (tanpa menghapus topik / mengubah topik yang ditahan `[-]`), dokumen strategi & analitik, eksperimen di luar PLAYBOOK yang bisa dijalankan lewat alat yang ada, serta daftar aksi manual untuk Ari (hal yang hanya bisa dilakukan di aplikasi).

## Batas alat (sudah dicek)
- Buffer paket gratis: **first comment tidak tersedia** (ditolak "requires a paid plan", 26 Nov) → komentar pancingan/pin hanya bisa manual oleh Ari.
- Buffer tidak memberi jumlah followers, sumber trafik (FYP %), atau kurva retensi → butuh link profil publik (followers) dan screenshot TikTok Studio dari Ari.
- Balas komentar, pin komentar, live, duet/stitch: hanya manual di aplikasi.

## Profil
- YouTube: https://www.youtube.com/@zuno-loop (channel ID UC1e3a5QkjTFIEiN0x1FyrgA)
- Instagram: https://www.instagram.com/zunoloop
- TikTok: https://www.tiktok.com/@zunoloop
- Akses otomatis (cek 26 Nov): IG & TikTok menolak pengambilan otomatis (robots.txt); halaman YouTube hanya memberi nama, deskripsi, kata kunci (tanpa angka subscriber/views); RSS YouTube juga ditolak. Angka subscriber/followers harus dari konektor (vidIQ/Supermetrics, disambungkan Ari 26 Nov) atau screenshot.
- **1 Des: vidIQ aktif di run terjadwal** → followers dicatat harian di `analytics/followers.csv` (TT 664, IG 6, YT 36). vidIQ belum terhubung ke channel YouTube (daftar channel kosong untuk akun syahpurbachtiar@gmail.com) → retensi/sumber trafik YT belum ada. Paket vidIQ 150 kredit/bulan: profil TT+IG = 10 kredit/hari; outlier search hanya Senin.
- **3 Des: vidIQ `get_channels_by_ids` (5 kredit) memberi subscriber YT terkini (39) — dipakai sebagai pengganti `channel_stats` yang hanya punya snapshot 28 Nov.** Kredit vidIQ sisa 85 (reset 26 Des): profil TT+IG tiap hari, `channel_videos` YT Senin/Kamis, outlier Senin.
- **1 Des: channel YouTube tercatat negara "US", topik "Film/Entertainment"** (vidIQ channel_stats) → ganti negara ke Indonesia di Studio (aksi manual).

## Temuan profil 26 Nov: identitas channel YouTube tidak cocok dengan isi
Deskripsi YouTube saat ini: "Fun ideas & useful discoveries every day" (bahasa Inggris). Kata kunci channel: "object talk, funny animation, grumpy objects, animated shorts, AI comedy, everyday items talking, 3D animation shorts, relatable comedy, speak up stuff" = sisa konsep lama (benda bicara/komedi), bukan konten sekarang (animasi 3D bahasa Indonesia: hal jijik/sampah jadi berguna). Penonton Short yang membuka channel tidak melihat janji yang jelas → alasan kuat views ribuan tapi subscriber tidak naik. Caption/hashtag hampir tidak berperan di feed Shorts.

Teks siap tempel (aksi manual Ari, sekali saja):
- **YouTube → Studio → Kustomisasi → Info dasar → Deskripsi:** "Hal jijik & sampah yang ternyata berguna, dibongkar pakai animasi 3D. Video baru tiap hari jam 19:30 WIB. Subscribe biar nggak ketinggalan!"
- **YouTube → Setelan → Channel → Kata kunci:** cara kerja, animasi 3d, daur ulang, sains, fakta unik, dari jijik jadi berguna, edukasi, teknologi, lingkungan
- **TikTok & IG bio:** "Hal jijik ternyata berguna 🔬 Animasi 3D tiap hari 19:30 WIB. Follow biar nggak ketinggalan!"
- **YouTube playlist** "Dari Jijik Jadi Berguna" berisi semua video maskot (11 Nov →); sematkan di beranda channel.
Metrik sukses: subscriber YouTube per 1.000 views naik (diukur lewat vidIQ/Studio) dalam 7 hari setelah diganti.

## Strategi aktif
| Mulai | Strategi | Alasan (data) | Metrik sukses | Status |
|---|---|---|---|---|
| 26 Nov | **Perbaiki identitas channel** (deskripsi & kata kunci YouTube bahasa Indonesia sesuai konten, bio TikTok/IG, playlist) | deskripsi/kata kunci YouTube masih konsep lama berbahasa Inggris | subscriber per 1.000 views YouTube naik dalam 7 hari | menunggu aksi manual Ari (teks siap di atas); cek 29 Nov: deskripsi YT masih lama |
| 26 Nov | **Selang-seling topik jijik ↔ non-jijik di antrean P1** (P1 kini habis; kapal tayang 29 Nov); 2 berikutnya: kapal-terumbu → keringat-jadi-air → ampas-kopi-bus → kentut-sapi → kaca-jadi-pasir … | IG jatuh di 2 video kotoran/serangga beruntun (bio-bus 150, lalat 218; ret. 24–27%) vs 4 video sebelumnya ±1.320; pemenang = tempat nyata + skala absurd (copenhill 4.738, air-laut 4.498); aturan Ari 13 Nov "jangan beruntun topik jijik" | kapal-terumbu (27 Nov) IG ≥ 1.000 & ret. IG ≥ 35% pada ±24 jam; rata-rata 4 video berikutnya total ≥ 2.500 | **dieksekusi** (topics.md diurut ulang 26 Nov); vonis 2 Des: sebagian — kapal IG 338 (gagal ≥1.000), ret. 50,8% ✔; dipertahankan |
| 24 Nov | Uji baris 1 "Judul?!" 3 video (lalat, kopi-gajah, air-ink) — sudah sesuai PLAYBOOK | TT turun −76% sejak 18 Nov | rata-rata TT ≥ 500 pada ±30 jam | **dihentikan — GAGAL (28 Nov): 122/116/115**. Caption bukan tuas TT; fokus diagnosa distribusi (TikTok Studio) |
| 27 Nov | **Uji alami IG kotoran vs non-kotoran** di stok terjadwal (tanpa ubah post); aturan antrean: **maks. 1 topik kotoran/serangga per 3 video** | IG 20–26 Nov: kotoran/serangga 174 vs non 1.193 (6,9×); air-ink 1.402 langsung setelah 3 kotoran | IG non ≥ 3× kotoran (kentut 28, ulat 30 vs kapal 29, ampas 1 Des) pada ±24 jam | **terkonfirmasi 29 Nov** (keringat 251 vs air-ink 1.412; 278 vs 1.238 sejak 15 Nov) → aturan diperluas: **kotoran/cairan tubuh/serangga maks. 1 per 3 video**; 2 Des: pengecualian ulat-styrofoam IG 1.419 / 49,9% → dipersempit ke kotoran/cairan tubuh/serangga menjijikkan (n=1); 3 Des: ampas IG 1.324 menguatkan "limbah akrab" ≠ jijik |
| 29 Nov | **Pecah 6 topik tubuh/kotoran beruntun 5–10 Des** (rambut, kertas-gajah, kentut, gas-tpa, popok, belatung): Buffer tukar kertas-gajah 6 Des ↔ bakteri-minyak 4 Des; antre-buffer jadi qris 9 → popok 10 → pesawat-kabut 11 → belatung 12 → lift 13 → sisanya | IG kotoran/tubuh 4,5× lebih rendah; 6 beruntun ≈ −6.000 views IG | IG rata-rata 4–13 Des ≥ 800 | **diusulkan ke Ari/produksi** (post Buffer & antre-buffer di luar wewenang analitik) |
| 29 Nov | Uji video jawaban komentar: minyak-goreng-sawit (tayang 28 Nov) | YT mulai memberi komentar (keringat 2) | ≥ 2 komentar YT & ≥ 4 total dalam 48 jam | **dihentikan — GAGAL (1 Des): 0/0/0 pada ±43 jam** |
| 30 Nov | Urut ulang 5 topik: eskalator → mrt-presisi → kontainer-pelabuhan → pdam-lantai-30 → jalan-tol-udara | IG biner: tempat/proyek mustahil ±1.300 vs proses industri biasa/gas tak terlihat ±200–470 | 5 video rata-rata IG ≥ 1.000 & YT ≥ 1.200 pada ±24 jam | dieksekusi; diperbarui 1 Des |
| 30 Nov | Diagnosa distribusi TikTok (Studio + 1 unggahan manual dari aplikasi) | TT 113–154 di 13 video walau ret. s.d. 44%; pesaing format sama (3D + VO Indonesia) dapat 100K–16M (vidIQ 1 Des) | penyebab teridentifikasi; unggahan manual TT ≥ 400 pada ±24 jam | menunggu Ari (prioritas #1) |
| 1 Des | **Antrean P2 ke topik Indonesia sehari-hari yang terbukti meledak di niche** (vidIQ outlier): mrt-presisi → flush-gedung-50 → kontainer-pelabuhan → pdam-lantai-30 → bensin-ke-spbu → jalan-tol-udara | outlier 30 hari: toilet kereta "ke mana?" 4,5M IG (49,9×), kereta belok 1,6M TT, eskalator 115K TT (4,9×), minyak/rig 239K TT | 6 video rata-rata IG ≥ 1.000 & YT ≥ 1.300 pada ±24 jam; flush IG ≥ 800 (uji kotoran versi Indonesia) | **dieksekusi** (topics.md 1 Des) |
| 1 Des | Lacak followers per platform harian + followers per 1.000 views | TT ±9, YT ±0,7, IG ±0,3 per 1.000 views (perkiraan 10 Nov–1 Des) | followers.csv terisi tiap run; TT +336 menuju 1.000 | **berjalan** — 3 Des: TT 662 (datar 3 hari), IG 7, YT 39; konversi YT turun ke ±0,35/1.000 views (+3 sub vs ±8.700 views sejak 28 Nov) |
| 3 Des | **Benda/tempat kelihatan sebelum konsep tak terlihat:** paket-besok-sampai → xray-bandara → etle-plat → darah-donor dipindah tepat setelah jalan-tol-udara, di depan jam-hp-atom/parabola/maps-macet/transfer/etoll | konsep sinyal kalah (co2 IG 470, gps TT 37, wa YT 9); benda sehari-hari menang (kaca YT VPH 100 = start tercepat seri; ulat IG 1.423, ampas IG 1.324) | 4 topik pindahan rata-rata IG ≥ 1.000 & YT ≥ 1.300 pada ±24 jam | **dieksekusi** (topics.md 3 Des) |
| 2 Des | Detektor distribusi macet tiap run: (a) post Buffer error, (b) YT < 50 views pada ≥ 24 jam, (c) video TT/IG tak muncul di profil publik → baris pertama laporan + aksi manual Ari | ulat YT 4 views; ampas TT error 1 Des | tiap kegagalan terdeteksi ≤ 24 jam | **berjalan** — 3 Des: ampas TT ternyata tayang (post Buffer terpisah, 160 views; profil TT 25 video); ulat YT tertahan hari ke-3 |
| 28 Nov | **Urut ulang 5 topik P2 berikutnya:** jakarta-pompa → burung-kabel-pln → eskalator → mrt-presisi → kontainer-pelabuhan; topik sinyal/konsep tak terlihat (jam-hp-atom, parabola, maps-macet, transfer, etoll) ke belakang | konsep tak terlihat kalah (co2 IG 470, gps TT 43); pemenang = tempat nyata/benda kelihatan + "kok bisa?"; antre 7–16 Des sudah berisi 4 topik sinyal/jaringan | rata-rata IG ≥ 1.000 & YT ≥ 1.200 pada ±24 jam | **dieksekusi** (topics.md 28 Nov) |
| 28 Nov | Video jawaban komentar (minyak-goreng-sawit dari komentator YT) — dijalankan produksi | satu-satunya umpan balik langsung ke penonton; komentar masih langka (TT 3, YT/IG 0 per 7 hari) | video balasan ≥ 2 komentar di platform asal dalam 48 jam | **tayang 28 Nov 19:31**; data 30 Nov |

## Aksi manual Ari (paling berdampak, tidak bisa diotomatiskan)
1. ±5 menit setelah tayang 19:30: tulis komentar tebakan sendiri di TikTok & IG, lalu **pin**; balas setiap komentar dalam 1 jam pertama.
2. Ganti deskripsi/kata kunci YouTube + bio TikTok/IG + buat playlist (teks di bagian "Temuan profil").
3. **Prioritas:** uji 1 unggahan langsung dari aplikasi TikTok (bukan Buffer) + screenshot TikTok Studio "Sumber lalu lintas" + status akun. vidIQ sudah aktif (1 Des) untuk TT/IG publik; hubungkan channel YouTube ZunoLoop di vidIQ dan set negara channel = Indonesia.
4. Sesekali kirim screenshot TikTok Studio "Sumber lalu lintas" + kurva retensi, dan jumlah followers 3 platform (sampai konektor aktif di task).

## Log eksekusi
- 26 Nov: coba pasang first comment IG di post air-ink lewat Buffer → ditolak (fitur berbayar). Tidak ada perubahan pada post.
- 26 Nov: `topics.md` — antrean P1 diurut ulang (selang-seling jijik/non-jijik, kapal-terumbu di depan). Tidak ada topik dihapus; `[-] tinja-jadi-air` tetap ditahan.
- 26 Nov: Ari kirim link profil & menyambungkan vidIQ + Supermetrics. Cek profil publik: IG/TikTok ditolak robots.txt; YouTube hanya stub → temuan deskripsi/kata kunci channel tidak cocok. Konektor belum termuat di sesi ini.
- 27 Nov: tidak ada perubahan topics.md/Buffer; strategi baru = uji alami IG kotoran vs non; vidIQ/Supermetrics tidak termuat di run terjadwal; push ditolak (laporan diunggah lewat konektor).
- 28 Nov: vonis "Judul?!" = gagal untuk TT → strategi dihentikan. `topics.md` — 5 topik P2 berikutnya diurut ulang (jakarta-pompa, burung-kabel-pln, eskalator, mrt-presisi, kontainer-pelabuhan); tidak ada topik dihapus, baris `[-]` tidak disentuh. Buffer tidak diubah. Konektor vidIQ/Supermetrics berstatus connect_incomplete. Catatan: Buffer 28 Nov masih kentut-sapi walau log produksi menyebut minyak-goreng-sawit.
- 29 Nov: tidak ada perubahan topics.md (5 [ ] teratas sudah non-jijik) / Buffer. Aturan IG diperluas ke cairan tubuh (keringat IG 251, ret. 58%). Usulan ke Ari/produksi: pecah 6 topik tubuh/kotoran beruntun 5–10 Des (tukar kertas↔bakteri di Buffer; antre-buffer qris→popok→pesawat→belatung→lift). Profil: TT/IG gagal diakses (robots.txt); deskripsi YT masih lama. Konektor vidIQ/Supermetrics tidak termuat.
- 30 Nov (review #3, digabung 1 Des): topics.md — pdam-lantai-30 & jalan-tol-udara ke posisi 4–5; Buffer tidak diubah; frekuensi tetap 1/hari; usulan pecah 5–10 Des belum dijalankan; deskripsi YT masih lama.
- 1 Des: vidIQ aktif (25 kredit: profil TT/IG, video TT, channel_stats YT, outlier search). followers.csv dibuat. topics.md diurut ulang: flush-gedung-50 (posisi 2) & bensin-ke-spbu (posisi 5) naik berdasarkan outlier niche; tidak ada topik dihapus/dicentang, baris `[-]` tidak disentuh. Uji jawaban komentar dihentikan (gagal). Buffer tidak diubah. Bio TT/IG masih lama; YouTube negara US.
- 2 Des: ampas-kopi TT berstatus error; YT ulat tertahan; vidIQ 15 kredit (sisa 110); strategi detektor distribusi; topics.md & Buffer tidak diubah. (Baris ini digabung 3 Des karena push 2 Des ditolak.)
- 3 Des: ampas TT ternyata tayang 1 Des 19:31 (160 views) — post error lama tersisa di Buffer. topics.md: paket-besok-sampai, xray-bandara, etle-plat, darah-donor dipindah ke depan blok konsep tak terlihat (tidak ada topik dihapus/dicentang, `[-]` tak disentuh, 4 baris teratas tetap). vidIQ 20 kredit (sisa 85); YT 39 subscriber. Buffer tidak diubah. Push git ditolak lagi → unggah via konektor GitHub. SUMMARY.md dipadatkan (riwayat lengkap di git history).
