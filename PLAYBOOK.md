# PLAYBOOK — Video harian ZunoLoop (otomatis)

Tujuan tiap run: 1 video edukasi 3D 9:16 berbahasa Indonesia (85–115 detik) → push ke repo ini → jadwalkan ke YouTube, Instagram, TikTok via Buffer pada **19:30 WIB hari yang sama**. Tidak ada manusia yang menunggu: jangan bertanya, ambil keputusan terbaik, catat di `log.md`.

Contoh kualitas yang jadi patokan: `pipeline/examples/mesin-cuci/` (scene.html + data.json) dan `videos/mesin-cuci-3d.mp4`.

## KISI (BACA PERTAMA — sejak 15 Nov 2026)
`REVISI.md` = daftar SEMUA revisi Ari (R01, R02, …) dan penegaknya. Revisi yang tercatat TIDAK BOLEH terulang.
Gerbang wajib per video, berurutan, semua harus exit 0 / lulus:
1. `python3 -I pipeline/lint_scene.py $W` — sebelum render penuh (kode, naskah, riset).
2. Render penuh → sampul.
3. `python3 -I pipeline/qc.py $W` dan `python3 -I pipeline/zfight.py $W`.
4. Cek mata semua `$W/qc/sheet_*.png` + crop close-up + `cover.png` dengan daftar MATA di REVISI.md.
Gagal di mana pun → perbaiki → ulangi dari gerbang yang gagal. Masalah realita/revisi diperbaiki sampai lolos (tanpa batas putaran); bila tetap tidak bisa, JANGAN publikasi, catat di log, kabari Ari.
Karakter: `render(t)` WAJIB memanggil `checkCast(THREE,C,sc,groundFn,{U})` (`kit/physics.js`) sebelum `FX.end()` — groundFn mengembalikan tinggi permukaan di (x,z) (lantai, lereng `yAt`, atap). Kaki melayang/tembus, skala salah, sendi lepas = GAGAL otomatis. Di lereng pakai pose `ski` + `AS.skiGear`, di dinding `climb` + `AS.placeClimber`.
Benda umum WAJIB dari `pipeline/kit/assets.js` (lihat `pipeline/examples/asset-gallery/`); bila butuh benda baru yang akan muncul lagi, tambahkan ke assets.js + uji di galeri (zfight 0) dulu.

## 0. Persiapan (±3 menit)
```bash
cd <repo>/pipeline && npm i three@0.170.0 --no-audit --no-fund
pip install --break-system-packages soundfile numpy   # playwright + chromium sudah ada
SLUG=<slug-topik>; W=/tmp/zl/$SLUG; mkdir -p $W/mp3; ln -s <repo>/pipeline/node_modules $W/node_modules; ln -s <repo>/pipeline/kit $W/kit
```
Cek kuota Buffer dulu: `get_account` → org `6ac1597aca8206e9ab9d50f7`, batas `scheduledPosts` = 10 untuk SELURUH organisasi. `list_posts` status scheduled; kalau sisa slot < 3, berhenti dan catat di log (jangan hapus post orang lain).

## 1. Topik
Ambil baris pertama yang belum dicentang di `topics.md` (format: [P1|P2] slug — topik | HOOK). Antrean sudah selang-seling dua pilar:
- **P1 "Dari Jijik Jadi Berguna"**: bahan menjijikkan/terbuang → diolah jadi berguna.
- **P2 "Di Balik Hal Biasa"**: sistem raksasa tak terlihat di balik hal yang dialami tiap hari. Pola wajib: mulai dari aksi kecil sehari-hari si "kamu" (kirim chat, scan QRIS, naik lift) → kamera ZOOM OUT ke skala sistemnya (menara, kabel bawah laut, satelit, pusat data) → ZOOM IN sampai level mekanisme terkecil yang terverifikasi (sensor, sinyal, elektron, katup). Bedah lebih dalam dari "cara dibuat": tunjukkan KENAPA tiap komponen harus ada. Hindari topik yang mekanismenya rahasia perusahaan (tidak bisa diverifikasi).

## 1b. Riset (WAJIB sebelum menulis — tidak boleh mengarang)
- Cari dengan WebSearch/WebFetch minimal **3 sumber terpercaya**, utamakan sumber primer: situs resmi lembaga/perusahaan (NASA, PUB Singapura, Gates Foundation, Climeworks, operator fasilitas), jurnal/universitas, badan pemerintah/PBB, lalu media besar (BBC, Reuters, AP, National Geographic, dll). Hindari blog anonim, konten AI, forum, dan situs tanpa penulis/tanggal.
- Pahami prosesnya sampai detail: urutan tahap, nama mesin/komponen, prinsip kerjanya, angka kunci (kapasitas, persen, suhu, tahun, lokasi).
- Tulis `$W/research.md`: daftar sumber (judul, penerbit, URL, tanggal) + **tabel fakta**: `fakta | angka/nama | sumber #`. Setiap fakta harus ada di ≥1 sumber terpercaya; angka penting dicek silang ke ≥2 sumber bila memungkinkan.
- Kalau sumber berbeda, pakai angka yang paling konservatif/terbaru dan sebutkan secara umum ("hampir", "lebih dari"). Kalau sebuah klaim di hook/topik ternyata tidak terbukti, **perbaiki hook-nya** agar akurat (jangan dipaksakan) dan catat di log.
- Tidak boleh ada kalimat naskah yang memuat fakta di luar tabel fakta. Penyederhanaan boleh, distorsi tidak.
- Salin `research.md` ke repo `research/<slug>.md` saat publikasi.
- **SATU VIDEO = SATU LOKASI (revisi Ari 14 Nov 2026, kasus Dubai/Israel):** semua angka & kejadian di naskah harus dari fasilitas/negara yang sama dengan judul. Fakta dari tempat lain DILARANG (mis. pipa hisap 1,4 km milik Sorek Israel dibacakan seperti milik pabrik Dubai). Kalau topik di topics.md menyebut dua tempat, pilih satu (yang di judul). Kolom `lokasi` WAJIB ada di tabel fakta; baris yang lokasinya beda dengan judul dicoret.
- Warna/bentuk visual yang tidak ada di sumber (mis. "laut jadi hijau") jangan dikarang; tampilkan apa adanya.

## 2. Naskah (18–26 kalimat, total 230–320 kata → video 85–115 detik) — seri "Dibongkar" (P1 / P2)
Durasi 85–115 detik (keputusan Ari 10 Nov 2026, patokan akun @kalbotau ±1:45 dengan 1,29 juta likes): cukup panjang supaya tiap masalah & solusi tersampaikan utuh. Panjang hanya boleh dari tahap nyata, setiap kalimat WAJIB masalah→solusi baru atau visualisasi masalahnya, bukan pengisi. Tempo cepat: ganti shot tiap 2–4 detik. Hook + masalah pertama harus selesai dalam 3 detik pertama.
TANPA nomor seri ("Dibongkar #N" dihapus dari judul, caption, dan naskah — keputusan Ari 11 Nov 2026). Gaya: kasual, kalimat pendek, "kamu", bahasa Indonesia sehari-hari. Semua fakta dari `research.md`.
FORMAT WAJIB = rantai MASALAH → SOLUSI bertahap, persis seperti video mesin cuci (`pipeline/examples/mesin-cuci/data.json`). Penonton "ikut membangun" sistemnya dari versi paling primitif; tiap kalimat menutup satu masalah dan membuka masalah baru, sehingga penonton terus penasaran ke kalimat berikutnya.
- K1 = HOOK. **Inti kejutannya harus terucap dalam 2 detik pertama** (≤ 10 kata, kata kuncinya di depan), mis. "Chat WA-mu nyelam ke dasar laut dulu!" — BUKAN "Chat WA-mu ke kakak di Belanda… hampir pasti nyelam…". Boleh mengganti hook `topics.md` asal lebih bikin berhenti scroll DAN tetap akurat (tabel fakta). **Judul video = hook ini persis** (lihat langkah 7).
- K2 = versi PALING PRIMITIF dengan sudut "kamu": "Kalau kamu cuma <cara paling sederhana>, kamu udah <setengah jalan>… tapi <masalah besar>."
- K3..K(n-2) = tiap kalimat = SATU masalah nyata dari tahap sebelumnya + SATU solusi (mesin/part/tahap nyata) dengan pola bergantian:
  "Tapi <masalah>. Jadi kamu pasang/tambah <solusi>." · "Masalahnya, <masalah baru>. Makanya <solusi>." · "Terus <efek samping solusi tadi>…"
  Solusi selalu memunculkan masalah berikutnya (efek samping, bahaya, sisa kotoran, energi, dll). Jangan ada kalimat yang cuma informasi tanpa masalah/solusi. Sisipkan 1 angka mengejutkan yang terverifikasi.
- K(n-1) = "Selamat, kamu udah bikin <sistem>." + payoff singkat bila muat (mis. "…airnya lebih bersih dari air keranmu.").
- K(n) = ajakan singkat tanpa nomor seri, mis. "Follow, besok kita bongkar yang lain… mau apa?" (≤ 12 kata).
Contoh pembuka (kencing-astronot): K1 "Astronot di luar angkasa minum air kencingnya sendiri… dan airnya lebih bersih dari air keranmu." K2 "Kalau kamu cuma saring pakai kain, kotorannya nyangkut… tapi baunya dan zat garamnya masih ikut." K3 "Tapi di luar angkasa nggak ada gravitasi, air nggak mau netes ke bawah. Jadi kamu pasang drum yang muter biar airnya kepental ke dinding." …
Topik bertanda SENSITIF: tone hormat & ilmiah, tanpa candaan.
Tulis ke `$W/data.json`:
`{"slug","hook":"<versi singkat hook, KAPITAL, ≤28 karakter>","lines":[...],"chips":[...],"problems":[...],"stageKeys":[...],"keys":[...]}`
(`problems` = masalah singkat per kalimat untuk baris kecil label tahap, KAPITAL ≤22 karakter, "" bila tidak ada. `stageKeys` = bagian judul tahap yang disorot biru: satu kata, frasa beberapa kata, atau "*" untuk seluruh judul — pilih yang paling enak dibaca. `keys` = kata/frasa yang dikotak biru di subtitle bawah. `stageKeys` dan `keys` TIDAK harus sama.)
(`chips` = nama tahap/mesin per kalimat, kosong "" untuk K1, K2, dua terakhir; KAPITAL, ≤18 karakter.)
Adegan 3D: K1–K2 tampilkan "bahan jijik/awal" (P1) atau aksi sehari-hari si ayah (P2) secara bersih & tidak vulgar; tahap proses = mesin/alat/fasilitas nyata; adegan akhir = hasil/sistem utuh.

### 2a. DUNIA 3D HARUS MASUK AKAL (WAJIB — revisi Ari 11 Nov 2026)
1. **Skala dunia nyata.** Semua benda dimodelkan dengan ukuran asli × `C.M` (unit per meter dari kit; ayah = 1,70 m). Patokan: pintu 0,9×2,1 m · rumah 1 lantai ±3,5 m (atap ±5–6 m) · motor 1,9 m panjang × 1,1 m tinggi · mobil 4,5×1,5 m · kotak pos ±1,2 m · tiang listrik 9–12 m · menara BTS 30–60 m · kapal kabel 100–150 m · kabel laut dalam ±2–3 cm (dekat pantai berlapis baja ±5 cm) · repeater ±1 m · rak server 2 m · HP ±15 cm. Orang TIDAK boleh lebih besar dari rumah/kendaraan. Kalau ukuran asli membuat karakter tidak bisa memegang/berinteraksi dengan benda, JANGAN dipaksakan (jangan perbesar benda/perkecil orang) — tampilkan bendanya sendiri dengan close-up.
2. **Karakter hanya di tempat yang masuk akal.** Karakter muncul di darat/rumah/jalan/kantor/dek kapal/ruang server (sebagai pengunjung/teknisi). TIDAK di bawah laut, di dalam kabel/pipa/mesin, di luar angkasa, atau di skala mikroskopis. Karakter TIDAK wajib ada di setiap adegan; adegan tanpa karakter dijelaskan lewat suara, label, panah, chip.
3. **Lokasi terpisah dan utuh, BUKAN diorama potongan.** Dilarang "potongan tanah" (rumah lalu tanahnya terpotong tegak jadi laut, sisi tanah terlihat seperti kue lapis). Tiap tempat dibuat sebagai lingkungan nyata yang utuh dan menerus ke cakrawala (tanah/rumput/jalan meluas, laut meluas, langit): mis. **Adegan rumah** (rumah, jalan, BTS di sebelah) → **adegan pantai** (stasiun kabel di tepi pantai, kamera turun dari pasir ke ombak lalu menyelam) → **adegan dasar laut** (pasir, batu, kabel, repeater) → **adegan data center**. Perpindahan tempat lewat gerak kamera (terbang/menyelam/zoom) atau cut, bukan dipaksakan dalam satu frame.
4. **Penampang/cutaway HANYA untuk benda**, bukan untuk geografi: boleh memotong kabel serat optik, mesin, pipa, HP untuk menunjukkan isinya (mis. inti kaca + cladding + pelindung dengan berkas cahaya memantul). Konsep abstrak (kecepatan cahaya, enkripsi, sinyal) WAJIB divisualkan lewat benda 3D nyata seperti ini, bukan karakter di ruang kosong dengan garis.
5. **Tidak ada yang tembus.** Benda padat bertemu benda padat (jangkar–kabel, tangan–HP, kaki–lantai, kapal–air, kabel–batu) harus berhenti di permukaan atau menimbulkan akibat fisik yang benar: jangkar menyangkut → kabel tertarik → PUTUS jadi dua potongan dengan ujung serabut terlihat. Yang boleh "menembus" hanya yang di dunia nyata memang tidak padat: aliran air, berkas cahaya/laser, gelombang sinyal, dan grafis (panah/label).
6. **Peran karakter logis.** `ayah` = "kamu". Penerima pesan/orang lain dewasa = `ibu` atau `orang` (dewasa generik). Penyadap/orang jahat/orang asing = `orang` (JANGAN anggota keluarga, apalagi anak). Anak hanya sebagai anak (bertanya, ikut melihat).
**Gaya @kalbotau (WAJIB, hasil bedah 10 Nov 2026):**
- **Gagal dulu, baru solusi:** tiap MASALAH divisualkan terjadi di layar (melengkung, patah, bocor, runtuh, meledak kecil) dengan chip "✗ <masalah>"; solusinya lalu muncul dan diuji ulang dengan chip "✓ <hasil>". Boleh efek teks onomatope besar miring (mis. "KRAAAK!", "BLUP!") dan efek mundur "◀◀ ULANG" saat percobaan gagal.
- **Label tahap kiri atas** (di bawah UI nama akun): baris kecil KAPITAL "• MASALAH: <masalah singkat>" + judul tahap tebal; sorotan biru = `stageKeys[i]` (kata, frasa, atau "*" seluruh judul).
- **Subtitle karaoke**: per kelompok 2–4 kata, hanya kata yang sudah diucapkan yang tampil (TANPA kata abu-abu/transparan), kata aktif pop; sorotan biru = `keys[i]`. Semua ini sudah ditangani `FX.karaoke`.
- **Label nama part di scene** (teks kecil KAPITAL + garis penunjuk) saat part pertama kali muncul; `FX.label` otomatis menghindari tabrakan dengan subtitle/label lain dan tidak keluar layar (kalau tidak ada tempat, label tidak ditampilkan — pilih posisi lain).
- **SAFE ZONE teks**: y < 300 px (nama akun/"Audio asli"), y > 1500 px (caption/deskripsi aplikasi), dan x > 960 px (tombol like/share) tidak boleh berisi teks penting.
- **TIDAK ADA YANG TUMPANG TINDIH (revisi Ari 11 Nov 2026)**: teks apa pun (boom/SELAMAT!, ULANG, chip, label, subtitle) TIDAK boleh menutupi wajah karakter, emblem/dada jaket, layar HP, atau part yang dibahas; panah TIDAK boleh menimpa label tahap, label, chip, atau wajah. Caranya: setiap frame, setelah `FX.begin()`, daftarkan area terlindung: `FX.avoidPts(titikWajah, 18, true)`, `FX.avoidPts(titikEmblem, 8, true)`, `FX.avoidPts(sudutLayarHP, 4, true)` (lihat `render()` di `pipeline/examples/gps-einstein/scene.html`). FX lalu otomatis memindahkan/mengecilkan teks ke ruang kosong, memotong panah, dan menggeser subtitle. Kalau teks penting hilang karena tidak ada ruang, mundurkan kamera (beri langit/latar kosong), jangan matikan perlindungan.
- **Label tahap** kini teks putih + garis tepi gelap + bayangan (terbaca di langit, laut, maupun luar angkasa) — jangan diganti hitam.
- **Tangan**: pakai tangan anatomis kit (bagian 4b3, R36). Jari tidak boleh patah/menekuk ke arah tidak wajar; jangan mengatur jari atau pergelangan manual.
- **Memegang HP**: `c.phone(sisi, hp)` — jari melingkari tepi jauh, jempol di tepi dekat, layar menghadap pemegangnya. Tidak boleh ada jari masuk ke HP. Close-up layar HP = sudut pandang mata karakter (POV) dengan tangan memegang HP terlihat; sembunyikan lengan lain yang terlalu dekat kamera.
- **Analogi sehari-hari** minimal 1 (mis. "kayak penggaris: tidur gampang ditekuk, berdiri susah banget") dan konteks Indonesia (motor, sawah, gang, dll) bila relevan.
- **Visual cerah & REALISTIS**: siang hari terang, tapi SEMUA objek (maskot, part, mesin, bangunan, lingkungan) 3D detail ala video mesin cuci: material PBR (logam/plastik/karet/kain/kaca/beton), bevel, baut, sambungan, tekstur. DILARANG gaya low-poly/kotak/kartun datar. Objek lingkungan di `kit-demo` (pohon kerucut, pipa polos, rumah sederhana) hanya placeholder — wajib diganti model detail sesuai topik.
- **Ending (disepakati 11 Nov 2026)**: adegan "Selamat!" = close-up ayah selebrasi (dada ke atas, wajah utuh) + konfeti + `boom('SELAMAT!')` 1–2 detik → kamera mundur ke shot lebar yang proporsional (ayah boleh kecil di frame) → frame terakhir dibuat menyambung ke frame pembuka K1 (lokasi, angle, pose ayah sama) supaya video berulang mulus. **Revisi Ari 12 Nov 2026:** urutan akhir = close-up "Selamat!" → zoom out → bidikan lebar yang SAMA PERSIS dengan frame pertama setelah sampul (scene t=0: kamera, pose, ekspresi, FOV identik; satu fungsi pose `aK()` + `camA()` dipakai K1 dan K19). Di pose awal/akhir mulut ayah HARUS terlihat jelas (senyum kecil yang terbaca di bidikan lebar), jangan terlihat seperti tak punya mulut. Cek: ambil frame di 0.4 s dan frame terakhir `final.mp4` (ffmpeg `-ss 0.4` dan `-sseof -0.05`), bandingkan dengan Read — hanya subtitle yang boleh beda.
- Jangan menyalin aset, karakter, nama, atau kalimat khas akun itu; ambil polanya saja.

**Kit maskot & efek (WAJIB dipakai, `pipeline/kit/`)** — contoh lengkap: `pipeline/examples/kit-demo/scene.html`, pratinjau: `pipeline/kit/preview-maskot.png`.
- `makeCast(THREE,RoundedBoxGeometry,cam)` → `ayah` (tokoh utama = "kamu", tampil di K1 dan "Selamat", plus adegan lain yang secara fisik masuk akal — lihat 2a), `ibu`, `kakak`, `adik`, `orang` (dewasa generik bertopi). Jangan ganti desain/warna/emblem dan JANGAN ubah `root.scale` — skala karakter sudah ukuran asli; benda yang menyesuaikan pakai `C.M` (unit per meter).
- Mata otomatis menatap kamera; untuk menatap benda yang dibahas isi `C.ayah.gaze = new THREE.Vector3(...)` (posisi dunia). Atur posisi kamera SEBELUM memanggil `act()`.
- DILARANG T-pose / kedua lengan lurus ke samping. Karakter selalu sedang melakukan aksi yang cocok. Close-up wajah minimal sebatas dada (wajah utuh, tidak terpotong).
- Tiap frame: `C.ayah.act(aksi, detikSejakMulaiAksi, ekspresi)`. Aksi: idle, walk, wave, point, think, shock, celebrate, facepalm, present, hold, crouch. Ekspresi: normal, happy, shock, worried, think, wink. Sesuaikan aksi dengan kalimat: masalah → shock/facepalm + worried; ide solusi → think lalu point; hasil → present/celebrate + happy.
- `makeFX(...)` dipanggil di `render(t)` setelah `R.render`: `FX.begin()` → `stage(problems[i], judulTahap, stageKeys[i], u)` → `karaoke(lines[i], keys[i], progres)` → efek momen (label/chip/arrow/emote/boom…) → `FX.end()` (WAJIB: label & chip digambar di sini setelah dicek tabrakan). Ganti overlay lama (#hb/#chip/#cap) dengan FX; hook tetap tampil besar di K1 (pakai `FX.boom` atau stage).
- Kuota minimal per video: ≥4 `chip` (✗ bad untuk tiap masalah, ✓ good untuk tiap solusi), ≥6 `label` nama part, ≥3 `emote` (!, ?, idea, sweat, love — hanya di adegan yang ada karakternya), ≥2 `boom` onomatope (KRAAAK!, BLUP!, WUSSH!, DUAR!), ≥1 `rewind` (ULANG) setelah percobaan gagal, `lines` untuk angin/panas/kecepatan bila relevan, `confetti` + `boom('SELAMAT!')` di adegan akhir, `flash` kecil tiap ganti adegan.
- Gerak kamera ala @kalbotau: **ganti shot setiap 2–4 detik — juga DI DALAM satu kalimat panjang** (satu kalimat 7 detik = minimal 2 shot). Dilarang satu angle bertahan > 4 detik. Campur wide, close-up reaksi (shock/think), POV/over-the-shoulder, top-down untuk skala, dan punch-in cepat saat momen gagal.
**Hook visual 2 detik pertama (WAJIB):** begitu sampul 0.4 s lewat, K1 langsung menampilkan momen paling aneh/kontras (mis. bubble chat terjun menyelam ke laut) dengan gerak kamera cepat (punch-in/whip), bukan wide shot diam. `hook` di data.json berupa pertanyaan/klaim kontras (mis. "KENCING JADI AIR MINUM?") dan tampil besar di layar sepanjang K1.

## 3. Suara
**Utama dan satu-satunya (keputusan Ari 13 Nov 2026): Gemini TTS** (Google AI Studio, domain `generativelanguage.googleapis.com`); JANGAN pakai layanan suara lain. API key dibaca dari variabel environment `GEMINI_API_KEY` (diset Ari SEKALI di pengaturan environment cloud, 11 Nov 2026) — JANGAN pernah ditulis ke repo/memori/log dan JANGAN minta key ke Ari lagi; kalau variabel kosong, JANGAN ganti ke suara lain: simpan riset+naskah+scene di `wip/<slug>/`, kembalikan centang topik ke `[ ]`, catat di log "tertahan: GEMINI_API_KEY kosong" dan kabari Ari. Catatan: kuota gratis ±10 permintaan/hari PER MODEL, jadi buat SELURUH naskah dalam SATU permintaan (`gemini-2.5-flash-preview-tts`, voice `Puck`, teks = kalimat dipisah baris kosong, TANPA instruksi gaya karena ikut terbaca), lalu potong audio per kalimat dengan pencarian jeda diam (DP: pilih N−1 titik diam terdekat dengan proporsi jumlah kata; jangan pakai penanda waktu dari model teks — hasilnya melebihi durasi audio, tidak bisa dipakai, terbukti 11 Nov 2026), simpan ke `$W/mp3/NN.mp3`, verifikasi semua potongan dengan transkripsi (`gemini-3.5-flash-lite`, BUKAN `gemini-3.5-flash`: kuota gratis 20 permintaan/hari/model dan verifikasi memakai 19, jadi model terpisah; retry bila HTTP 429; salah dengar nama seperti "Pureit" tidak masalah selama urutan benar). Angka dan nama merek ditulis ejaan lisan di versi `tts` di data.json ("empat puluh delapan", "New Water"), teks tampil tetap angka. Tempo 1.0 bila total ≤ 115 detik. Satu video = satu suara (jangan campur model/suara). Skrip siap pakai (key dari env `GEMINI_API_KEY`): `python3 pipeline/gemini_tts.py $W` → `$W/full.wav`; `python3 pipeline/gemini_cut.py $W` → potong ke `$W/mp3/NN.mp3` (buat dulu folder `mp3/`); `python3 pipeline/gemini_verify.py $W` → cetak "bermasalah: 0" bila lolos; lanjut `build_audio.py`.
R34: setelah `gemini_cut.py` jalankan `python3 pipeline/voice_gate.py $W` — bila ada kalimat/seluruh video bukan suara Puck (F0/warna melenceng), generate ULANG suara (jangan dipakai); build_audio meratakan volume tiap kalimat otomatis. Long form: tiap bab dicek bersama (`voice_gate.py bab1 bab2 ...`), narasi yang diganti tanpa render ulang memakai `remix_vo.py`.
Lalu: `python3 pipeline/build_audio.py $W 115` (115 = batas maksimal; tempo bicara dipercepat paling banyak 1.15×, jadi kalau total > 115 detik, PENDEKKAN naskah lalu generate ulang kalimat yang berubah, jangan dipaksa cepat). Mengisi starts/durs/total di data.json + mix.wav. **Tempo harus SAMA untuk semua kalimat** — jangan pakai `build_audio_keep.py` (mempercepat sebagian kalimat saja) kecuali darurat dan dicatat di log.

## 4. Scene 3D
Salin `pipeline/examples/kit-demo/scene.html` (kerangka cerah + maskot + FX) ke `$W/scene.html`; ambil sistem `part()`/highlight/model detail dari `pipeline/examples/mesin-cuci/scene.html` bila perlu. Pertahankan `render(t)`, `window.__render/__ready`, dan fungsi kamera. Ganti SEMUA model & animasi dengan benda topik hari ini:
- Adegan K1–K2: versi primitif dikerjakan maskot `ayah` (mis. menimba, menyaring, mengirim surat). Tangan/benda TIDAK boleh menembus objek lain. Semua ukuran pakai `C.M` (lihat 2a).
- Tiap part muncul di kalimat yang menyebutnya (`part(name, sceneIndex, endIndex, flyOffset)`), modelnya harus menyerupai part asli (bentuk, material logam/plastik/karet, detail).
- Adegan akhir: lihat aturan Ending; sistem/benda utuh, proporsional, tidak terpotong.
- R33 subtitle: `FX.karaoke(text,key,p)` TANPA argumen y; posisi terkunci di kit. Wajah maskot harus di luar pita y≈1280–1520 (di atas ±1250 atau di bawah ±1540) — atur kamera, bukan subtitle. Cek: `qc_fx.json` subtitle-wajah = 0.
- R32 burung/hewan bertengger: kaki WAJIB `AS.perchFoot(parent,{r})` (kawat/batang bulat, origin di puncak permukaan) atau `{front,back}` (tepi balok); badan tegak lurus kawat (yaw ≈0/π), tarsus tertanam di perut. Cek crop kaki depan+samping.
- Tanpa progress bar. Caption & chip dari data.json.

### 4a. Shot list WAJIB (tulis dulu sebelum coding, simpan di `$W/shots.md`)
Satu baris per kalimat: `K# | part yang dibahas | jenis angle | gerak kamera | posisi kamera [x,y,z] → target [x,y,z]`.
Aturan sinematografi (video harus atraktif, bukan asal):
- **Variasi angle**: pakai campuran dari — wide establishing, 3/4 depan, samping (profil), belakang, top-down (dari atas), low-angle (dari bawah ke atas), close-up/makro detail part, POV/"dari dalam" (kamera di dalam tabung/pipa/mesin), dan cutaway penampang. Minimal 6 jenis angle berbeda per video.
- **Tidak boleh** dua shot berturut-turut memakai sisi/angle yang sama (mis. depan → depan). Satu kalimat > 4 detik dipecah jadi ≥2 shot (tulis tiap shot di shots.md dengan waktu mulainya). Selang-seling kiri ↔ kanan, atas ↔ bawah, jauh ↔ dekat.
- **Tiap adegan punya gerak kamera sendiri** (bukan diam): orbit pelan, push-in (dolly maju), pull-out, crane naik/turun, truck/geser samping, atau tilt — variasikan antar adegan. Implementasikan di `camAt(i,t)` per adegan (mis. tabel `MOVES[i]`).
- **Transisi**: perpindahan kamera antar adegan 0.8–1.2 s ease-in-out; boleh whip/punch-in cepat untuk momen dramatis (bahaya, kecepatan tinggi).
- **Close-up wajib** saat part kecil dibahas (seal, katup, sensor, filter, membran): part mengisi ≥ 40% tinggi frame.
- Part yang dibahas harus jelas terlihat: tidak tertutup part lain/dinding (pakai cutaway/clipping, atau sembunyikan dinding sementara), dan di-highlight.
- Framing 9:16: objek utama di area y 300–1250 px; subtitle di y ±1250–1450; jangan taruh part penting di bawah subtitle atau di safe zone.

### 4b. Detail realistis WAJIB
- Bentuk mengikuti part asli (cek foto referensi lewat WebSearch bila perlu): proporsi benar, bevel/rounded edge (`RoundedBoxGeometry`), baut/mur, sambungan pipa (flange/klem), kabel, label/LED, ventilasi, rusuk penguat.
- Material sesuai: logam (metalness 0.8–1, roughness 0.2–0.4), plastik (roughness 0.4–0.6), karet (hitam, roughness 0.8+), kaca/air (transparan), beton/kain (tekstur kanvas).
- Gerak mekanis nyata: putaran, aliran cairan (partikel/tetesan), katup buka-tutup, getaran, lampu indikator — sesuai kalimat yang sedang dibicarakan.
- Pencahayaan 3 titik + environment (sudah ada di template); bayangan aktif.

### 4b1. Cek realita visual (WAJIB sebelum coding — evaluasi Ari 15 Nov 2026, video copenhill)
- Di `research.md` tambahkan tabel **fakta visual**: `benda | warna/material/bentuk asli | ukuran asli | sumber (foto/operator)`. Setiap benda utama di scene harus mengikuti tabel ini, bukan tebakan. Contoh: lintasan CopenHill = matras sintetis Neveplast **8 warna hijau** (Swedice) — benar hijau, tapi penonton mengira salju putih.
- **Sisi kiri/kanan benda & hewan (19 Des 2026, kasus sapi-berjendela: kanula riset di sisi KIRI, model awal di kanan)**: sisi kanan model = `atas × depan` (maskot: depan +z → kanan +x). Kalau riset menyebut sisi, cek di pratinjau dari arah hadap hewan; cara cepat memindah sisi tanpa mengubah kamera: cerminkan model (`scale.x=-1` bila hewan menghadap ±x) lalu sesuaikan kamera yang memakai koordinat dunia.
- **Bila kenyataan bertentangan dengan dugaan penonton** (lintasan ski hijau, laut keruh, dsb.), naskah/chip WAJIB menyebutnya ("bukan salju — matras sintetis hijau") supaya tidak dikira salah. Jangan diam.
- **Sambungan benda harus menyatu, bukan ditempel**: cerobong/tiang/menara yang berdiri di atap miring wajib punya alas/kerah (flashing) atau tertanam dalam atap; tidak boleh terlihat ujung silinder datar memotong bidang miring. Sambungan pipa pakai flens, kaki mesin pakai pelat dasar.
- **Pose manusia harus sesuai aktivitas**: pemanjat = tubuh menempel dinding, tangan & kaki di pegangan berbeda tinggi, harness + tali ke atas (bukan berdiri tegak); pemain ski = lutut menekuk, tongkat, condong ke lereng; pekerja = memegang alat. Bila kit maskot tidak punya pose itu, tambah pose di kit (sekali, lalu dipakai ulang) — jangan pakai pose 'hold'/'idle' sebagai pengganti.
- **Tokoh & klaim berwaktu (R25, 15 Nov 2026)**: tokoh nyata dari sumber dikenalkan sekali dengan nama + peran ("Pak Suhadi, ketua koperasinya, …"), bukan "ketuanya" tanpa pengantar; klaim yang bisa berubah ("sejak…", "belum beli lagi") diberi batas waktu sumber ("sampai Maret 2021"); klaim dulu-vs-sekarang ditampilkan sebagai perbandingan (5 tabung → tinggal 1 nganggur), bukan satu benda diam.
- **Gerak & pegangan realistis (R26–R27, 16 Nov 2026)**: karakter berjalan selalu MAJU ke arah hadapannya dan menuju tujuan yang disebut naskah (mis. membawa jerigen ke kotak setor); jangan pernah menggeser `root` berlawanan arah hadapan. Benda di tangan WAJIB lewat `A.hold(1, benda)` + `A.aim(1, sumbuBenda, arahDunia)`; jangan menaruh benda di titik tengah dua tangan. Menuang: pose `pour`, wadah miring, mulut wadah tepat di atas tujuan (atur posisi badan dari pose yang sudah mapan supaya tidak meluncur). Ukuran benda genggam ikut aslinya (botol 600 mL Ø6,4 cm, jerigen 5 L). Uji pose baru di galeri pegangan sebelum dipakai.
- **Tidak ada yang tembus & mesin nyata (R28–R29, 17 Nov 2026 — botol menembus tong; botol masuk mesin cacah tanpa lubang)**: setiap scene memakai `kit/collide.js`: `COL=makeCollide(THREE,U)`, daftarkan wadah/mesin/sabuk sebagai `COL.solid` (tong = `shell`, corong/bak = `rshell`, pelat = boundingBox mesh), benda lepas sebagai `COL.item` (botol = kapsul), ruang tempat benda boleh lenyap/muncul sebagai `COL.intake` (dalam corong, ruang pisau, bak penerima), lalu `COL.check(sc,cam,{t,shot:k,ground})` tiap frame → `tembus-*`, `tembus-lantai-*`, `hilang-*`, `muncul-*` masuk qc_fx.json → qc.py GAGAL. Tumpukan (tong, gundukan) disusun dengan `COL.settle` (dijatuhkan sampai tidak menembus), bukan posisi acak. Mesin dibangun dengan komponen nyata dan ukuran dari tabel fakta visual: rangka + kaki berpelat, corong masuk TERBUKA dengan rongga gelap, konveyor bersekat yang kepalanya di atas bukaan (benda jatuh masuk), motor + transmisi/sabuk + pelindung, saluran keluar, panel kontrol. Proses masuk → diolah → keluar wajib terlihat (shot luar + shot penampang mesin yang sama).
- **Tidak ada kedap-kedip di lantai/tekstur (R30, 17 Nov 2026)**: scene WAJIB deterministik — tekstur & posisi pakai `hash(k)`, DILARANG `Math.random`, `Date.now`, `performance.now`, atau state yang bergantung urutan frame (render memakai 2 browser selang-seling). Sebelum render penuh, render.py menjalankan gerbang determinisme; kalau GAGAL, perbaiki scene dulu — jangan render ulang berkali-kali. Saat coding tekstur lantai: pola halus kontras rendah, tidak ada garis 1–2 px kontras tinggi. Tekstur canvas buatan sendiri (pasir, ubin, sel surya) WAJIB dihaluskan (`c.filter='blur(2px)';c.drawImage(c.canvas,0,0)`) dan garis ≥3 px; cek cepat tiap shot dengan kamera bergerak SEBELUM render penuh: `python3 -I pipeline/flickseg.py $W t0 75` → kedip lokal harus 0.
- **Pose tubuh proporsional & natural (R31, 26 Nov 2026 — kaki jongkok air-ink 'seperti lepas sepatu')**: apa pun posisinya (berdiri, duduk, jongkok, tiduran, berjalan, memegang), tiap anggota tubuh harus menyambung wajar: paha–betis–telapak satu rantai, sepatu mengikuti betis, telapak rata saat menapak, sendi dalam batas anatomi (lutut ≤2,35 rad, pergelangan kaki ≤0,75 rad, siku ≤2,7 rad), pinggul di atas telapak (seimbang), tangan menyentuh benda yang dipegang/disentuh. `checkCast` menolak otomatis (`sendi-*`, `pergelangan-tertekuk`, `telapak-miring`, `tidak-seimbang`). Pose baru/diubah di `mascot.js`: tinggi pinggul DIHITUNG dari rantai kaki (bukan angka tebakan), uji di galeri pose (samping, depan, 3/4, belakang, semua tokoh) + crop tubuh utuh di pratinjau sebelum render penuh. Jangan pakai pose yang tampak janggal dari sudut kamera shot itu — ganti sudut atau pose.
- QC 4c ditambah pertanyaan per frame: "Kalau ini foto asli, apa yang terlihat palsu?" — tempelan, sambungan, pose kaku, warna tak sesuai sumber → perbaiki dulu. Selama belum lolos, perbaiki lagi (tanpa batas putaran untuk masalah realita; batas 5 putaran hanya untuk polesan).

### 4b2. Aturan teknis render (revisi Ari 14 Nov 2026 — penyebab kedap-kedip & "AI amatir")
- **Rentang kedalaman dinamis WAJIB**: `import {makeLiquid,autoNear} from './kit/water.js'` lalu di `render(t)` tepat setelah `cam.lookAt(tg)` panggil `autoNear(cam,tg,U)`. Near tetap 5 cm + far 2,6 km membuat jalan aspal 2 cm di atas pasir hilang-muncul per frame (169 frame kedap-kedip di video Dubai, 3 di NEWater).
- **Tidak boleh ada dua permukaan sebidang**: lapisan di atas tanah ≥ 2 cm dan materialnya `polygonOffset:true, polygonOffsetFactor:-1, polygonOffsetUnits:-4`. Ruangan dari `box(...)` BackSide alasnya menempel lantai → material lantai WAJIB polygonOffset (ruang pompa Dubai berkedip karena ini).
- **Air = benda cair kontinu, BUKAN bola**: tuangan/aliran/semburan pakai `L.pour()` / `L.stream()`; isi bak/tangki/gelas pakai `L.body()`; panggil `L.update(t)` tiap frame (`const L=makeLiquid(THREE)`). `dots()` (bola) HANYA untuk benda yang memang butiran: mikroba, garam/ion, debu, gelembung, percikan kecil, kepulan uap.
- **Laut biru tua**: tekstur laut `noiseTex('#14528f',['#1a5f9e','#0f4687','#2d6fb0'],5000,4,[300,150])`; pinggir pantai boleh sedikit lebih terang. Jangan ubah warna laut tanpa dasar sumber.
- **Sampul + autoNear**: `coverPose()` WAJIB mengatur ulang `cam.near` (mis. `cam.near=m(.05)` atau sesuai jarak benda sampul) sebelum `updateProjectionMatrix()`, karena near dari shot terakhir bisa sampai 5 m dan memotong benda sampul.
- **Asap/uap/debu halus = sprite lembut** (`THREE.Points` + tekstur gradasi bulat transparan), BUKAN bola padat; bongkahan (abu, batu, sampah) = bentuk bersegi tak beraturan, BUKAN bola halus; api = sprite gradasi aditif yang naik & berkedip, BUKAN kerucut.
- **PANAH TIDAK DIPAKAI (keputusan Ari 14 Nov 2026: panah merah/biru di video Dubai & copenhill mengganggu, tidak jelas dari mana ke mana)**: default 0 `FX.arrow`. Ukuran (tinggi/panjang) cukup dengan label. Gerak/aliran ditunjukkan oleh benda 3D yang bergerak (jeruji, kipas, air/uap mengalir). Pengecualian HANYA untuk aliran tak kasatmata (udara/gas/panas) dan wajib berupa aliran 3D di jalur aslinya (mis. `L.stream` tipis transparan atau kepulan bergerak) dari sumber ke tujuan + label, bukan panah datar di layar. Bila tetap ada panah, `kit/fx.js` menjepitnya di atas pita subtitle dan tabrakan tercatat di `qc_fx.json`.

- **Kawat/jaring halus yang bergerak JANGAN pakai `alphaTest`** (19 Des 2026, lak-kutu-permen: ayakan digoyang → qc kedip lokal detik 31): pada jarak jauh mipmap + alphaTest membuat garis muncul-hilang tiap frame. Pakai `transparent:true, depthWrite:false` tanpa alphaTest, atau garis geometri.
- **Badan tokoh dikunci, bukan diikutkan ke tangan** (19 Des 2026, lendir-siput: viol `meluncur-orang`): bila posisi akar tokoh disetel agar tangan pas di sasaran, hitung sekali dari pose tetap (mis. `act(pose,1)`), kunci, baru `act(pose,u)` + `armTo` lagi — jangan setel ulang tiap frame mengikuti ayunan pose.
- **`reset()` WAJIB mengembalikan intensitas lampu & emissive yang diubah shot lain** (22 Des 2026, telur-vaksin-flu: gerbang R30 gagal 69% piksel di 40,06 s). Shot pencahayaan khusus (mis. candling meredupkan lampu ruang: `LINH.intensity`, `lini.userData.dl.intensity`, `GLOWSH.emissiveIntensity`) membuat semua shot set yang sama jadi terang/gelap tergantung urutan render 2 browser. Semua properti yang disentuh shot — termasuk lampu, `emissiveIntensity`, `material.opacity`, dan `visible` benda lain — harus ditulis ulang di `reset()`.
- **Jangan matikan `visible` untuk benda yang "muncul"** (22 Des 2026, lebah-pagar-gajah: `muncul-sarang` 2 frame): COL.check menandai `visible` false→true sebagai benda muncul dari udara. Untuk animasi muncul, biarkan `visible=true` sepanjang shot dan pakai skala (`Math.max(.002,k)`) saja.
- **Latar jauh (bukit/gunung) harus kena kabut** (22 Des 2026, lebah-pagar-gajah): kerucut besar yang dekat (z −600, tinggi 230) terlihat seperti baji hijau datar memotong langit. Taruh di luar ~80% jarak kabut (`outdoor(...,fn,ff)`) dan rendahkan sampai puncaknya < ~7° di atas cakrawala supaya jadi punggungan berkabut.
- **Sampul: bahan tembus pandang hilang** (22 Des 2026, lalat-mandul: sayap lalat tak terlihat di sampul). `cover.py` membuang piksel dengan alfa < 235 saat memotong hero, jadi material `transparent:true` (sayap, kaca, air) lenyap. Untuk benda cov, klon materialnya: `transparent=false; opacity=1`.
- **(24 Des 2026, ginjal-babi)** Render penuh HANYA setelah semua 24 adegan lolos mata di pratinjau (awal, tengah, akhir tiap adegan) dan `render.py W viol` = 0. Kasus: 3× render penuh sia-sia karena gambar baru dicek setelah render.
- **(24 Des 2026)** `Cm()` sudah berisi `m()` → jangan `Cm(m(x),…)` (benda/label terlempar jauh dari kamera).
- **(24 Des 2026)** Setelah adegan diubah, hapus SEMUA folder frames/ bila batas adegan ikut kena (sisa frame lama muncul di ujung adegan dan tidak tertangkap qc).
- **(24 Des 2026)** Gambar harus menunjukkan apa yang diucapkan: "disambung" = pembuluh benar-benar menempel (TubeGeometry dari titik ke titik). Anatomi: aorta di kanan layar, vena cava di kiri layar.
- **(24 Des 2026)** Kolom `lokasi` riset diisi lokasi sebenarnya per fakta; jangan diseragamkan demi lint. Angka berjalan (jumlah pasien, rekor) dicek ulang dan diberi batas waktu di naskah.
- **(24 Des 2026)** Tokoh nyata perempuan pakai `C.wanita` (perempuan dewasa generik, rambut sebahu), bukan `C.orang`.
- **Tatapan SEMUA tokoh diisi sebelum `act()`** (19 Des 2026, madu-luka: zfight menandai mata peneliti; amber: qc R30 tidak deterministik): tokoh tanpa `c.gaze` menatap `cam.position` milik frame SEBELUMNYA (kamera baru diatur setelah `st`). Di `render(t)` isi `C.orang.gaze=sh.cam(u,T)[0].clone()` (sama seperti ayah) sebelum `sh.st`, dan di `st` tulis `TW.gaze=...` SEBELUM `TW.act(...)`.
- **Fakta visual riset wajib terlihat** (19 Des 2026, lendir-siput: tabel fakta visual menyebut sarung tangan karet saat panen, render awal tangan telanjang): sebelum render penuh, cocokkan tiap baris tabel 'fakta visual' dengan pratinjau.

### 4b3. Tangan & jari realistis (R36, 25 Des 2026)
Acuan: seri horor "Lantai Tiga" (dokumen Project `claude/lantai-tiga/standar-visual.md`), tampilannya disetujui Ari. Bentuk tangan = MakeHuman (CC0) di `kit/hand.js` + `kit/hand_data.js`, dibuat ulang lewat `pipeline/tools/export_hand.py`.

**Pilih fungsi menurut cara orang asli memegang benda itu** (semua dipanggil SETELAH `c.act()` dan posisi `root`):
| Situasi | Fungsi | Sumbu benda |
|---|---|---|
| Botol, gelas, gagang, tongkat, tali jinjing | `c.hold(sisi, benda)` lalu `c.aim(sisi, arahLokal, arahDunia)` | X = sumbu yang digenggam, origin = titik genggam |
| HP | `c.phone(sisi, hp)` | X = panjang, +Y = layar |
| Pena, alat suntik, sikat kecil, obeng halus | `c.pen(sisi, alat, jariJariBatang)`; ujung harus kena titik → `c.tool(sisi, alat, ujungLokal, titik, arah)` | +X = ujung kerja, origin = titik jepit |
| Benda kecil/bulat di telapak | `c.palm(sisi, benda, along)` | +Y = atas |
| Kotak/nampan ditumpu | `c.tray(sisi, benda, along)` + tangan lain `c.press(...)` | origin = tengah dasar |
| Telapak menempel bidang (sisi kotak, meja, kaca) | `c.press(sisi, titik, normalKeluar, arahJari)` | – |
| Menunjuk ke benda/layar | `c.pointAt(sisi, titikDunia)` — jangan `act('point')` saja kalau yang ditunjuk ada di samping/belakang | – |
| Minum, menuang, payung, barbel | `c.hold` lalu `c.tool(sisi, benda, ujungLokal, titik, arah, {axis, muka:[normalLokal, arahDunia, bobot]})`: `axis` = sumbu benda yang diarahkan (jempol sisi 1 ada di −X, jadi mulut botol/ujung payung = −X), `muka` = sisi yang harus menghadap kamera | X = sumbu genggam |
| Pose lengan bebas | `c.reach(sisi, {W, pole, f, p})`: W pergelangan dari bahu, f arah jari, p arah telapak | – |
| Bentuk jari | `c.shape(sisi, 'relax'/'open'/'flat'/'tray'/'point'/'fist'/'chin'/'claw')` | – |

`c.tool` menghitung banyak percobaan: panggil sekali saat awal, simpan rotasi sh/el/wr, pasang ulang tiap frame (contoh `INJ` di `examples/katak-tes-hamil`).

**Topik di luar tubuh: contoh `examples/long-miskin/` (25 Des 2026)**
- Ari: topik video panjang jangan organ semua. Selang-seling tema tubuh dengan tema lain. Tema uang terbukti rame di Kok Bisa? (dua video 1,56–1,89 juta views).
- Adegan bisa digarap sebelum suara ada: `tl0.py` membuat perkiraan waktu tiap kata dari naskah. Begitu suara jadi, jalankan `tl.py` + `kata.py`, semua adegan bergeser sendiri.
- Kuota suara kebuka jam 15.00 WIB. Rekam per grup di bawah ±200 kata; grup 250 kata hasilnya makin keras dan jedanya hilang di ujung.
- `potong.py` memotong per kalimat lebih teliti dari `gemini_cut.py` (menghitung tanda baca). Angka rasio di luar 0,8–1,25 = cek ulang.
- Tokoh `tandonG`: isi(level), bocor(n), hl[i].set(lubang, tambal), halus (menetes). Set `rmh` = rumah dengan tandon di atap, keran gaji, empat keran wajib. Properti uang: `koinU`, `hpB` + `layar`, `kalB`, `jasG`, `mobilG`.
- Alis tokoh utama untuk `worried` di `kit/mascot.js` miring ke dalam, jadi kelihatan marah. Di video ini dibalik (`-.26`) lewat salinan kit lokal; kit bersama belum diubah.

**Cara tercepat: mulai dari `examples/long-diabetes/` (25 Des 2026)**
- Waktu tiap kata dihitung otomatis: `tl.py` lalu `kata.py`. Di adegan pakai `w('B2','enam')` (kata ke-n: argumen ketiga), jangan ketik detik. Kalau suara diganti, semua adegan ikut bergeser sendiri.
- Adegan ditulis berurutan dengan `N(waktuSelesai,{…})`; kartu dengan `kartu(i,waktuSelesai)`. Celah antaradegan tidak mungkin terjadi.
- `sound.py` juga memakai `w()`, jadi efek suara ikut pas.
- Suara: kalau `gemini-2.5-flash-preview-tts` habis jatah, `gemini-3.8-flash-tts` suara Puck masih bisa (balasannya sudah berupa berkas WAV: buang 44 byte pertama).
- Teks di atas jalan merah: kuning atau putih, jangan merah muda. Batang perbandingan paling tinggi ±1,3 supaya angka muat di atasnya.
- Benda yang dipakai beberapa adegan (kalender, meja, alat ukur) wajib disetel ulang posisi, putaran, dan skalanya di tiap adegan.

**Video panjang berikutnya: mulai dari `examples/long-jantung/` (25 Des 2026)**
- Urutan kerja yang terbukti: naskah → suara per grup (±5 grup) → `tl.py` → set & tokoh inti dulu (`pA1_tokoh`, `pA2_set`) → adegan per bagian + lembar → `lembar2.py` (3–4 titik tiap adegan) → `det.py` → render penuh → `sound.py`.
- `det.py` membandingkan titik tengah semua adegan dengan urutan maju dan mundur. Beda >8 = ada keadaan yang bocor antaradegan (skala, warna, `visible`, posisi). Perbaiki di fungsi reset/pose bersama, jangan di satu adegan saja.
- `beat(t,hz)`: hz harus tetap selama satu adegan. Kalau detaknya melambat, kirim fase yang sudah diintegralkan (`beat(1.2*u-.06*u*u,1)`), kalau tidak gambar bergetar.
- Objek kerumunan (`crowd`) wajib diisi `at()` di SETIAP adegan yang memakai set itu.
- Kuota suara gratis: 10 permintaan per hari per key; jangan ganti kalimat setelah kuota habis. Ragu kata terdengar apa: minta 2 model transkrip + lihat spektrogram.

**Pelajaran video ginjal (25 Des 2026)**
- Mulut botol harus di bibir: sasaran `c.H.mouth.getWorldPosition()`, tutup botol dilepas, arah dari pantat botol ke mulut turun ke dalam. Cek jarak sisa yang dikembalikan `c.tool` ≈ 0; kalau tidak, ganti arah/kutub atau dekatkan badan.
- Benda besar (stoples, mangkuk, kotak): cari titik sentuh dengan raycast dari sisi tangan, lalu `c.press` di titik itu. Jangan taruh tangan di koordinat kira-kira.
- Hitungan `c.tool`/`c.press` dilakukan sekali dari badan diam (`act('idle',1)`) SEBELUM `act` frame itu, simpan kuaternion sh/el/wr, pasang tiap frame. Kalau dihitung dari pose yang sedang bergerak, dua browser render memberi hasil beda (kedip). Contoh `siap()/pasang()/kena()` di `pipeline/examples/long-ginjal/2kit.js`.
- Sakit perut/lapar: dua telapak menempel perut, satu di atas satu di bawah; bukan jari saling bersilang.
- Pose IK memakai kuaternion; menimpa `sh.rotation`/`el.rotation` setelah `act` membuat pergelangan salah arah. Pakai `c.reach`.

**Parameter baku**
- Panjang tangan ±62% tinggi muka (rentang 62–82%). Tangan pria, wanita, anak beda bentuk.
- Jari menutup sampai MENYENTUH permukaan, tidak menembus, tidak menggantung. Saat rileks, jari makin menekuk ke arah kelingking.
- Kepalan: empat jari terlipat sejajar, jempol melintang di DEPAN telunjuk + jari tengah.
- Genggaman: empat jari dari satu sisi, jempol dari sisi lawan.
- Pergelangan menekuk maksimal ±70° dan miring ±43°; putaran telapak dibagi ke lengan bawah, bukan di pergelangan saja.
- Benda selebar telapak atau lebih (paket, nampan, panci) dibawa DUA tangan.
- Dada-dada: telapak ke penonton, siku tetap, yang mengayun lengan bawah.

**Cek wajib tiap shot bertangan**: pratinjau, lalu lihat dari dekat 3 sisi. Tanya: jempol di sisi yang benar? ujung jari ada yang muncul menembus benda? pergelangan patah? benda ditahan sesuatu, atau melayang?

### 4b4. Tampilan realistis: 11 teknik (R38, 29 Des 2026) + makhluk hidup tidak tembus (R37)
Acuan gaya: Vespa realistis di jalan batu basah (kiriman Ari 29 Des). Contoh lengkap yang sudah lolos: `examples/serum-darah-kuda/`.

| # | Teknik | Di `kit/real.js` |
|---|---|---|
| 01 | Procedural noise | variasi warna per bahan, dihitung di shader (`RL.mat(jenis)`), tidak ada warna rata |
| 02 | Bump mapping | tinggi dari noise yang sama; bulu mengikuti atribut `flow`, kayu mengikuti `axis` |
| 03 | Roughness map | kekasaran ikut noise; basah = licin (`paving`, `soil`) |
| 04 | Ambient occlusion | AO dipanggang di model + AO layar (`ao`, `aoR` meter) |
| 05 | Directional shadow | satu matahari/jendela, peta bayangan rapat di sekitar objek (`shadow:{r,at,size}`) |
| 06 | Subsurface scattering | kulit, telinga, daun, cairan (`sss`, atribut `thin`) |
| 07 | Planar reflection | genangan & meja licin (`refl:{y,hide:[lantainya]}`) |
| 08 | Fresnel rim | tepi bulu/kain/kaca (`rim`) |
| 09 | Distance fog | `fog:{col,sun,d,h}`; pilih d dari jarak latar, latar jauh tidak boleh jadi putih |
| 10 | Emissive bloom | lampu/api = MeshBasicMaterial berwarna >1; `bloom`, `thr` |
| 11 | ACES tone mapping | langkah terakhir di `RL.frame`; renderer `NoToneMapping`, `antialias:false` |

**Pola kode**
```js
const RL=makeReal(THREE,R,{W,H,U}); const E=await RL.env('kit/env/sunrise.exr');   // sunrise (luar), hall (lab/ruang), forest (hutan)
RL.look(scene,{env:E,envI:1.8,sun:[x,y,z],sunCol,sunI,sky,shadow:{r,at,size},fog,refl,exp,bloom,ao,aoR,dof});
RL.mat('wood'|'paving'|'plaster'|'metal'|'cloth'|'skin'|'leaf'|'straw'|'soil'|'coat'|'strand'|'scale'|'organic'|'glass'|'liquid'|'tile'|'polish'|'plastic',{color,...})
RL.realize(scene,(mt,obj)=>['jenis',{opsi}]|null)   // menambal bahan lama; panggil sekali setelah set jadi
RL.frame(scene,cam,{focus:jarakMeter,dof:0..1})      // pengganti R.render
```
**Model**
- Hewan utama: dipahat dari anatomi (SDF elipsoid + tabung, `pipeline/tools/realis/`), bukan rakitan tabung/kotak. Kuda siap pakai: `kit/horse.js`. Hewan baru: tulis otot & tulang di berkas seperti `horse.py`, lihat `look.py` dari 3 sisi, baru `export.py`.
- Mobil hatchback siap pakai: `kit/mobil.js` (`MB=await loadMobil(THREE,RL,U,'kit/')`; `c=MB.mobil({cat:0xe39a12})`, `c.remuk(0..1)` = depan ringsek, `c.jalan(m)`, `MB.kursi({kosong})`, `MB.setir(C,N,U)` + `.userData.buka(0..1)`, `MB.pita(titik,normal)` = sabuk/pita). Garis pintu, lampu, dan kaca dipotong tepat (`clip()` di `tools/realis/mobil.py`), jadi tepinya tidak bergerigi.
- Kantong udara: `kit/airbag.js` (`AB.make(bahan).set(ms)`, pose boneka `BNT.set(AB.pose(ms))`). Hasil simulasi kain + tekanan gas `tools/realis/airbag.py`; varian `airbag_b` tanpa orang.
- Orang duduk menyetir: `m_sopir` (tangan menggenggam lingkar setir, sepatu). Boneka uji tabrak: `m_boneka` (8 pose, badan maju). Contoh: `examples/airbag-30-milidetik/`.
- Cara cepat: bahas benda besar (mobil, kursi) dengan SDF numpy + `marching_cubes`, lalu POTONG mesh dengan bidang skalar untuk celah/jendela. Selesai hitungan detik, tepi licin di resolusi berapa pun.
- Sabuk di atas baju berlipat: ambil puncak kain di bawah pita lalu luruskan (`sabukTegang`), jangan menempel verteks satu-satu (pitanya tenggelam di lipatan).
- Kursi yang dicetak dari badan orang terlihat rusak kalau kosong; pakai versi `kosong`.
- Anjing labrador siap pakai: `kit/dog.js` (`DK=await loadDog(THREE,RL,U,'kit/')`; `DK.make()`, `DK.pose(d,t,{jalan,neck,pitch,yaw,ekor,endus})`, `DK.jarak` untuk `COL.hewan`). Contoh: `examples/anjing-endus-kanker/` (fungsi `cium()` menaruh ujung hidung tepat di titik target, `keliling()`, `tatap()`, kamera relatif hidung `KT/KK`).
- Bulu pendek = lapisan helai (`RL.mat('bulu')`, 12 lapis, panjang per titik di atribut `aFur`), bukan `coat`. `coat` di benda kecil terlihat seperti kayu ukir. Biaya: ±4 dtk/frame saat anjing memenuhi layar.
- Penampang kepala anjing: `kit/potong.*` (contoh `MB` di `_makro.js`).
- Orang: `kit/orang.js` (p_diri, p_suntik, p_perah, p_lambai, m_baring, p_masinis = duduk memegang tuas, m_duduk = penumpang duduk). Pose baru lewat `pipeline/tools/realis/orang/petugas.py`; pegangan benda dihitung `cubit()` (ibu jari lawan telunjuk+tengah), target tembus <2 mm.
- Ular: fungsi `ular()` di contoh (kepala menyatu dengan badan, sisik prosedural).
- Pemandangan luar, langit, kereta, jembatan, peta relief, laut, kolam, gardu listrik: ambil dari `examples/kereta-rem-gempa/` (README-nya memuat daftar fungsi). Jangan menulis langit/bukit/laut dari nol lagi.
- Pesawat, awan badai, petir, kabin, hanggar, lautan awan, benda kecil di meja uji: ambil dari `examples/pesawat-kena-petir/`.
- Sentuhan orang-hewan: tentukan titik sentuh di kulit hewan dulu, lalu tempatkan ORANG dari titik itu. Daftarkan `COL.hewan` + `COL.orang`, baca angkanya di `window.__hidup`.

**Jebakan yang sudah pernah kejadian**
- Bobot tulang 8-bit harus berjumlah tepat 255; kalau tidak, permukaan bergerigi.
- Peta HDRI: titik matahari sering rusak (biru). `RL.env` sudah meredam; jangan pakai EXRLoader langsung.
- Kaca jangan punya warna difus (cairan di dalamnya jadi pucat) → jenis `glass`/`liquid`.
- Sisi teduh terlihat abu-abu → tambah pantulan hangat (HemisphereLight warna tanah) + isian lembut tanpa bayangan.
- Bayangan daun rapat di badan hewan terlihat seperti belang → arahkan ke lantai depan.
- Botol yang diisi dari atas harus terbuka; isi suntikan menentukan letak pendorong.
- Shot bertema dua makhluk: cek `window.__hidup`, bukan cuma `viol`.
- Shot sentuhan (menyuntik, memegang): kamera dari sisi ibu jari dan titik sentuh di garis tepi badan, supaya jari, alat, dan titik masuknya terlihat jelas. Dari sisi punggung tangan tampak seperti menembus walau angkanya aman.
- Bulu dari dekat (<1,5 m) memakai helai searah `flow` (otomatis di `coat`); pola titik-titik seperti anyaman = langkah sampel lebih besar dari butir noise.
- Papan/dinding yang ujungnya segaris dengan kusen = belang berkedip. Beri selisih 1-3 cm, lalu jalankan `zfight.py` SEBELUM render penuh (cukup satu detik contoh per shot: `zfight.py $W t1,t2,...`; tiap detik ±9 detik).
- Kepala ranjang, tiang, rak: ikuti ujungnya sampai menyentuh sesuatu; jangan ada kaki yang berhenti di udara.
- `FX.chip(teks,titik,u,'good'|'bad'|'info')`: argumen ke-4 bukan true/false (true/false = tulisan "undefined" di layar).
- `m_duduk` tanpa sepatu: tempel sepatu dari `p_masinis` (contoh di `_set3.js`), atau jangan perlihatkan kakinya.
- Label harus menempel ke bagian yang DIAM atau ikut bergerak; titik tetap di benda yang membuka akan menggantung di udara.
- Layar/monitor yang dibaca penonton: utuh dalam bingkai DAN di atas area subtitle (y < 62% tinggi layar).
- **Benda melaju cepat wajib motion blur:** tanpa blur, sambungan dinding dan bantalan rel tampak berkedip atau mundur (efek roda berputar terbalik) dan `qc.py` bisa gagal [1c]. Tulis gerak dunianya sebagai `s+(window.__dt||0)*laju`, render biasa, lalu `python3 -I pipeline/blur.py $W <nomor shot> 4` (±10 frame/menit) dan `render.py $W full` untuk menyatukan ulang. Taruh kamera di sisi DALAM tiang supaya tiang tidak menutup layar penuh.
- Pilih laju dunia supaya pola berulang (bantalan 0,625 m, panel 2,5 m) TIDAK bergeser ±setengah jaraknya per frame: laju/30/jarak jangan mendekati x,5. 55-62 m/dtk aman untuk set `luar`; 27 dan 37 m/dtk gagal. `flik.py` di contoh menunjukkan ubin mana yang berkedip.
- Berkas > 60 MB: `ZL_CRF=27 python3 -I pipeline/cover.py ...` (terlihat sama).
- Benda panas (cakram rem) = pijar berbentuk cincin lewat `emissiveMap`, bukan seluruh permukaan menyala rata (terlihat seperti dicat).
- Loop dengan dunia bergerak: shot penutup memakai `u-.4` supaya frame terakhir = frame pembuka.
- Dunia digulung cepat (tiang tiap 50 m): atur fase supaya tiang tidak menutup objek di frame pertama.
- Sudut membulat di kanvas tekstur yang pikselnya tidak persegi: `rr()` dengan jari-jari lebih besar dari setengah sisi pendek jadi bentuk pusaran; pakai `oval()` (contoh pesawat).
- Tulisan/lambang di benda tipis dua sisi (ekor pesawat): satu tekstur untuk dua sisi = huruf terbalik di satu sisi; bagi tekstur jadi dua paruh.
- Benda berulang yang bergerak (baling-baling, deretan jendela, butir arus): langkah per frame jangan 0,4–0,6 jarak antar benda, karena terlihat kedap-kedip di tempat. Hitung `kecepatan/30/jarak`; aman ≤ 0,33. Kipas 30 bilah: 7,3 rad/s, bukan 9,7.
- Aliran butiran (bau, udara, gas): pergeseran per frame = jumlah × kecepatan ÷ 30; kalau > 1 jarak antarbutir dan sudutnya berpola, berkedip (qc 1c). Pakai sudut acak per butir + kecepatan pelan. Jalurnya keluar lewat mulut wadah, jangan menembus dinding kaca.
- Benda jatuh ke wadah: benda itu sendiri yang mendarat dan diam; jangan ditukar kembaran (viol `hilang-…`). Cek mata apakah bendanya benar-benar terlihat di frame.
- `out.mp4` baru utuh setelah baris terakhir render.log berisi jalurnya; keberadaan berkas saja belum cukup.
- Panel lampu langit-langit: muka lampu harus ≥5 mm lebih rendah dari bingkainya, kalau sama tinggi berkedip (`zfight.py` menangkapnya).
- Rangka jendela jangan melempar bayangan ke tembok (`castShadow=false`), muncul bercak segitiga di tembok.
- Bagian mesh yang dipotong mengikuti gambar (penampang): pakai peta alpha halus + `alphaTest`, jangan mengandalkan tepi kisi (bergerigi).
- `clippingPlanes` butuh `R.localClippingEnabled=true` dan bahan milik sendiri per hewan (`make()` baru).
- Sebelum render penuh cek `df -h /`; sisa minimal 8 GB. Kalau kurang, hapus `frames/` video lama yang sudah terbit di repo.
- Kilat: maksimal 2 kedipan terang per detik, meredup halus (`denyut`), supaya aman buat mata dan lolos cek kedap-kedip.
- Orang bertopi di ruangan: tambah isian lembut dari arah kamera, kalau tidak matanya gelap.

**Kecepatan**: ±2,5-3 detik per frame (2 CPU) → video 105 detik ±2-2,5 jam. Mulai render paling lambat 3 jam sebelum tenggat. Kuda latar pakai `lod:1`. `render.py $W viol` dengan kit/real.js cuma ±40 detik (tidak menggambar), jadi jalankan SEBELUM render penuh juga. Sampul: `cover.py` otomatis memakai crf 25 (crf 19 = 80+ MB, batas GitHub 100 MB).

### 4c. Cek visual (QC)
`python3 -I pipeline/render.py $W shot <satu waktu tengah tiap adegan>` lalu Read `$W/contact.png`. Ambil frame di tengah SETIAP shot (bukan hanya tiap kalimat). Checklist per frame:
- angle sesuai shot list & beda dari shot sebelumnya; tidak ada angle yang bertahan > 4 detik
- **skala proporsional** (orang vs pintu/rumah/kendaraan/kapal sesuai patokan 2a)
- **karakter hanya di lokasi yang masuk akal** (tidak di bawah laut/dalam benda); tidak T-pose; wajah close-up utuh; mata menatap kamera/benda
- **lokasi utuh, bukan diorama potongan tanah**
- part yang dibahas jelas & besar; konsep abstrak tampil sebagai benda 3D nyata
- **tidak ada yang tembus** — untuk setiap momen kontak (jangkar, tangan, kapal, kabel) cek 3 frame: sebelum, saat, sesudah kontak
- teks tidak masuk safe zone, label tidak menabrak subtitle/label lain, tidak terpotong tepi layar
- tidak ada layar kosong/terhalang dinding
- **kamera adegan interior harus DI DALAM ruangan** (dinding bidang DoubleSide menutupi kamera di luar → layar kosong); posisi ayah dan kamera dicoba dulu di contact sheet sebelum render penuh
- **wajah (revisi Ari 12 Nov 2026):** crop frame close-up senyum lebar (adegan "Selamat!") dan frame diam awal/akhir, perbesar: gigi putih polos tanpa bintik/goresan hitam, mulut terlihat jelas, bibir wajar
Perbaiki sampai lulus semua (maks 5 putaran). Untuk cek gerak kamera, ambil juga 3 frame berurutan (awal, tengah, akhir) di 2–3 shot.
- **Setiap kali timing berubah (suara dibuat ulang, kalimat diganti, durasi beda)**: ULANGI 4c untuk SEMUA shot sebelum render penuh (video Dubai lolos tanpa ini).
- Untuk setiap shot dengan panah: ambil frame di 3 grup subtitle berbeda (awal/tengah/akhir kalimat), karena subtitle berganti tiap 2–4 kata.
- **Crop 100% tepi bangunan (revisi Ari 14 Nov: atap rumah copenhill berkedip)**: untuk tiap set luar ruangan, ambil 3 frame berurutan (t, t+1/30, t+2/30) saat kamera bergerak dan crop 100% area atap/tepi/sambungan; belang yang bergeser = permukaan sebidang. Atap/kanopi/papan yang menempel di dinding WAJIB menjorok ≥10 cm (ujung atap tidak boleh sama panjang dengan rumah). Detektor otomatis hanya menangkap frame yang meloncat, bukan belang kecil yang bergeser.

## 5. Render
`python3 -I pipeline/render.py $W full` (±40 menit untuk gaya lama, ±2-2,5 jam dengan kit/real.js; jalankan di background, cek berkala). Verifikasi `out.mp4`: 1080x1920, durasi = total, ada audio; ambil 6 frame dengan ffmpeg dan lihat.
### 5a. GERBANG QC WAJIB sebelum publikasi (revisi Ari 14 Nov 2026 — "jangan lempar ke Buffer sebelum dicek")
1. Setelah sampul (5b) jadi `final.mp4`: `python3 -I pipeline/qc.py $W` — exit code HARUS 0: kedap-kedip 0 frame, overlay bertabrakan 0 frame, 1080x1920 + audio + durasi pas, frame akhir = frame awal.
1b. `python3 -I pipeline/zfight.py $W` — exit code HARUS 0: tiap detik frame dirender ulang dengan kamera digeser 2 mm; ubin yang berganti pola = permukaan sebidang (z-fighting, mis. ujung atap rumah copenhill 14 Nov). Temuan disimpan di `$W/qc/zfight_<detik>.png` (kotak merah) — perbaiki geometrinya (menjorok/offset ≥2 cm + polygonOffset), render ulang.
2. Buka (Read) SEMUA `$W/qc/sheet_*.png` (1 frame/detik) satu per satu dan cek daftar 4c + 4b2 di tiap frame: air kontinu, laut biru, skala, tidak tembus, teks tidak menabrak, lokasi konsisten dengan judul.
3. Cek fakta akhir: setiap angka/nama di naskah ada di tabel fakta dengan lokasi yang sama dengan judul.
4. Gagal salah satu → perbaiki → render ulang → ulangi dari 1. Setelah 3 putaran masih gagal: JANGAN publikasi; catat di log & kabari Ari.
5. Tulis hasil QC di baris log (`QC: glitch 0, overlay 0, loop x.x, lembar N/N dicek`). Tanpa baris QC lengkap = belum boleh ke Buffer.

### 5b. Sampul (WAJIB, tema Midnight)
`python3 -I pipeline/cover.py $W "<Kata Kunci>," "<pertanyaan pendek?>"` → `$W/cover.png` + `$W/final.mp4` (sampul 0.4 s di frame pertama, audio digeser 0.4 s).
- Baris 1 (putih, besar): objek/aksi + koma, ≤ 12 karakter, mis. "Chat WA," "Air Kencing," "GPS,".
- Baris 2 (pill kuning): pertanyaan ≤ 18 karakter yang senada dengan hook/judul, mis. "lewat dasar laut?" "kok bisa diminum?".
- Tanpa tagline, tanpa logo/nama akun. Objek = render 3D adegan terakhir (otomatis).
- `cover.py` membuang piksel dengan alpha < 235 → benda transparan (kaca, air) HILANG dari sampul; di scene sampul (`window.__cover`) pakai material opak untuk gelas/air, dan susun objek di tengah frame (toilet+gelas: kamera jarak ±3.1 m, fov 36). Pastikan objek tidak terpotong tepi.
- Read `$W/cover.png`: judul & pill tidak tertimpa objek, semua elemen di dalam y 285–1635 (aman untuk grid IG 4:5). Kalau objek terlalu tinggi, ulangi dengan scene render yang objeknya lebih kecil atau ubah `mh` di cover.py.

## 6. Publikasi
```bash
cp $W/final.mp4 <repo>/videos/$SLUG.mp4 && cp $W/cover.png <repo>/covers/$SLUG.png && mkdir -p <repo>/research && cp $W/research.md <repo>/research/$SLUG.md && cp $W/scene.html $W/data.json -t <repo>/pipeline/examples/$SLUG/
git add -A && git commit -m "Video: $SLUG" && git push
```
(commit sebagai `Claude <noreply@anthropic.com>`). URL publik: `https://raw.githubusercontent.com/syahpurbachtiar-oss/zunoloop-media/main/videos/$SLUG.mp4` — cek `curl -sIL` = 200 dan content-length sama.

## 7. Buffer (19:30 WIB = 12:30 UTC; akun Buffer zona America/Chicago)
`dueAt` = hari ini `T12:30:00Z` dikonversi ke offset Chicago (CST −06:00 → `T06:30:00-06:00`; CDT −05:00 → `T07:30:00-05:00`). Kalau jam itu sudah lewat, pakai besok. `mode=customScheduled`, `schedulingType=automatic`. Asset: YouTube `{video:{url}}`; TikTok & Instagram `{video:{url, metadata:{thumbnailOffset:0}}}` (sampul = frame pertama).
- **YouTube: JANGAN lewat Buffer lagi sejak 31 Des 2026**, lihat `youtube/CARA.md`. Format lama untuk arsip:
- YouTube `6ac1643bea19ca0bde68cfb1`: metadata.youtube `{type:"short", title:"<judul> #shorts", categoryId:"27", privacy:"public", madeForKids:false, isAiGenerated:true}` (sejak 25 Nov 2026 Buffer menolak post YT tanpa `type`).
- TikTok `6ac15e0eea19ca0bde687599`: metadata.tiktok `{title:"<judul>", isAiGenerated:true}`.
- Instagram `6ae9be9de29c69a17148c2fc`: metadata.instagram `{type:"reel", shouldShareToFeed:true, isAiGenerated:true}`.
Caption (SEO, bukan hashtag generik): kalimat pertama = judul/hook; kalimat kedua memuat kata kunci yang dicari orang ("Cara kerja <benda/proses> …" / "Cara <bahan> diubah jadi <hasil> …"), lalu CTA TEBAKAN yang gampang dijawab dan nyambung isi video (pilihan/biner, jawabannya ada di video), mis. "Tebak dulu: HP-mu butuh sinyal dari berapa satelit biar tahu posisimu? 1 / 2 / 4 👇" — BUKAN "Komen alat apa yang harus kita bongkar" (0 komentar di 6 video; keputusan Ari 11 Nov 2026). Kalimat kedua = pemancing penasaran, JANGAN membocorkan jawaban. Lalu 3–5 hashtag niche: #carakerja #animasi3d + 1–3 spesifik topik (mis. #daurulangair #iss). DILARANG #fyp, #reels, #viral, #edukasi dan hashtag generik lain.
Judul = HOOK K1 persis (atau versi yang sama-sama menohok), TANPA "Dibongkar #N", ≤ 70 karakter, boleh 1 emoji, memuat kata kunci topik, mis. "Chat WA-mu Nyelam ke Dasar Laut Dulu?! 🌊". Kalimat pertama caption = judul yang sama.
Pastikan ketiga respons `status: scheduled`. Audio video WAJIB ≤48 kHz (Instagram menolak 96 kHz: 'issue with media', 14–15 Nov 2026); qc.py menolak otomatis.

## 8. Tutup
Centang topik di `topics.md`, tambah baris di `log.md` (tanggal, slug, durasi, 3 post id, catatan masalah), commit + push. Kirim ringkasan singkat ke user (SendUserMessage / PushNotification): topik, jam tayang, link video.

## 9. Mode draft & revisi (disepakati Ari 11–12 Nov 2026)
- **Mode draft** (diminta di awal run atau selama formula belum pas): lakukan langkah 0–6 (push video ke repo), JANGAN centang `topics.md` dan JANGAN sentuh Buffer; log.md ditandai DRAFT. Kirim videonya ke chat (`SendUserFile`) supaya Ari menonton dulu.
- **Revisi**: bila Ari menulis revisi, ULANGI dulu revisinya dengan kata sendiri (sebutkan tebakan yang ambigu) dan tunggu konfirmasi; baru kerjakan. Perbaiki akar masalahnya (mis. kit maskot) dengan perubahan sekecil mungkin, render ulang PENUH dengan kualitas sama (CRF 19, 1080x1920), cek frame, kirim ke chat. Jangan push video revisi sebelum Ari bilang approve.
- **Setelah approve**: push video (ganti file lama), jadwalkan Buffer langkah 7 (jam 19:30 WIB hari yang sama bila belum lewat), centang topik, ganti baris DRAFT di log.md dengan baris final (3 post id), update memori.
- Kit maskot (`pipeline/kit/mascot.js`) dikoreksi 12 Nov 2026: lapisan gigi/lidah/bibir mulut `happy` punya `renderOrder` eksplisit + jarak z lebih besar, mulut digeser ke depan `R*.03`, gigi `MeshBasicMaterial` polos (tanpa bintik hitam akibat z-fighting dengan rongga mulut), mulut `normal` lebih tebal & gelap supaya terlihat di bidikan lebar.
- Bila Ari sendiri menempelkan key Gemini di chat: simpan hanya di file chmod 600 di scratchpad (bukan repo/memori/log) dan ingatkan Ari me-rotate key karena tampil di transkrip.

## Aturan gagal
Jangan pernah posting video yang belum dicek visual. Jika langkah apa pun gagal 2x, hentikan run, catat penyebab di `log.md`, push log, kabari user. Jangan mengubah/menghapus post Buffer yang sudah ada.

## 10. Video panjang 16:9 (disepakati Ari 29 Nov 2026)
- Isi = gabungan Short yang sudah tayang & matang (R28–R31), **dirender ulang** 1920×1080 (bukan ditempel/bingkai blur). Tema pertama: "8 Sampah Jadi Berguna".
- Segmen: `python3 pipeline/to_land.py SRC DST` → kanvas 16:9, kalimat "Selamat…/Follow…" dibuang, fov ×0,72; cek pratinjau tiap shot (pinggir set tidak boleh tampak).
- Semua gerbang tetap wajib, jalankan dengan `ZL_LAND=1` (render.py / qc.py / zfight.py membaca 1920×1080; qc tanpa sampul & tanpa syarat loop). Lint: R22 tidak berlaku untuk segmen 16:9.
- Markas: maskot + meja 8 maket; tiap bab = "Nomor k" → tebakan 2 pilihan (chip) → segmen → jawaban (chip ✓/✕) di awal transisi berikutnya. Ajakan subscribe sekali, setelah bab 3. "Selamat!" hanya di penutup.
- Suara baru (markas) Gemini Puck; narasi segmen memakai mp3 Short yang sudah ada.
- Rakit: `python3 pipeline/assemble_long.py OUT spec.json` (potongan markas ↔ segmen, fade audio 0,12 s).
- **DIHENTIKAN Ari 24 Des 2026:** format gabungan Short tidak dibuat atau dijadwalkan lagi (lihat `long-ditahan.md`). Format pengganti: satu video satu topik, menunggu persetujuan Ari.
- **YouTube sejak 31 Des 2026: lewat YouTube Studio, bukan Buffer** (`youtube/CARA.md`, aturan di atas antre-buffer.md). Baris Buffer YouTube di bawah ini hanya sejarah.
- **Posting (permintaan Ari 8 Des 2026):** video panjang dijadwalkan lewat Buffer ke **YouTube saja**, tiap 3 hari pukul 19:30 WIB (dulu 17:00; ditolak karena jeda antar-posting YouTube wajib ±24 jam, 24 Des 2026), lewat baris `long-*` di antre-buffer.md (aturan di atas tabelnya). Aset: `videos/long-<slug>.mp4` (≤95 MB supaya muat di repo; yang lebih besar dikompres ulang H.264 ±1 Mbps) dengan **frame pertama = thumbnail.png** (1 frame, 1/30 detik) + thumbnailOffset 0, karena Buffer API tidak punya unggah thumbnail khusus. Siapkan dengan `exp/longprep.sh`. Long hanya boleh tayang setelah semua Short isinya tayang.
