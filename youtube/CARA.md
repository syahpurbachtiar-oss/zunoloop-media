# Menjadwalkan ke YouTube Studio lewat Chrome Ari

Butuh izin Ari dan Chrome-nya tersambung. Terbukti jalan 31 Des 2026 untuk 55 video (±80 menit).

1. Tambah video ke `jadwal.json` (slug, url, title, desc, date, time, long, size), push. Judul Short diakhiri ` #shorts`, maksimal 100 karakter. Video panjang: sampul 1280x720 di `sampul/thumb-<slug tanpa long->.jpg`.
2. Buka `https://studio.youtube.com/channel/UC1e3a5QkjTFIEiN0x1FyrgA/videos/upload?d=ud` (langsung membuka kotak unggah). Cek daftar Konten dulu supaya tidak dobel.
3. Alat unggah file Chrome dibatasi 3,8 MB, jadi halaman mengambil video dari URL raw repo per potongan 4 MB (header Range, ulangi bila gagal), dibuat jadi File, lalu dipasang ke `input[type=file]` + event `change`.
4. Isi `#title-textarea #textbox` dan `#description-textarea #textbox` (execCommand insertText), radio `VIDEO_MADE_FOR_KIDS_NOT_MFK` dan `VIDEO_HAS_ALTERED_CONTENT_YES`, cek kategori Pendidikan. Sampul: `#file-loader`.
5. `#next-button` 3 kali, `#second-container-expand-button`, jam di `#time-of-day-container input` (format 19.30 + event change), tanggal dengan klik `.calendar-day` di bulan yang benar. Zona waktu GMT+7 (waktu setempat).
6. Cocokkan tanggal & jam, klik `#done-button`, lalu `Oke` bila muncul, tunggu tulisan "Video Anda akan ... publik pada <tanggal>", `Tutup`.
7. Tunggu unggahan 100% sebelum video berikutnya. Batas waktu pakai hitungan putaran, bukan jam (timer tab latar melambat). Panggil halaman tiap ±1 menit.
8. Akhir: baca daftar Konten (Video + Shorts), pastikan jumlah, tanggal, tanpa dobel, kolom Pembatasan kosong.
