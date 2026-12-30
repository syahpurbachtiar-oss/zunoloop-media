# pesawat-kena-petir (31 Des 2026) — pesawat jet, awan badai, petir, hanggar

`python3 build.py` menyatukan bagian jadi `scene.html`; taruh `kit/` dan `node_modules` di folder kerja.

| Berkas | Isi yang bisa dipakai lagi |
|---|---|
| `_pesawat.js` | `pesawat({roda})` jet satu lorong ukuran asli (badan, kaca kokpit, sayap aerofoil + sirip, mesin berkipas, ekor berlambang, roda). `fusP(d,a)` = titik di kulit badan (d meter dari hidung, a sudut dari atas), `xS(z,k)` = titik di sayap |
| `_badai.js` | `kubah()` langit badai, `gumpal()` awan lewat (papan menghadap kamera), `petir(sc,a,b,{r,cab,k0,k1})` kilat bercabang 3 bentuk bergantian, `arus()` aliran di kulit badan, `denyut()` satu kilat lalu meredup, `KACA_` jendela kabin berisi awan |
| `_ruang.js` | `kab` kabin penumpang 3-3, `hgr` hanggar lengkap (rangka atap, lampu, panggung kerja), hidung terbuka + radar cuaca, `lab` kandang logam + pembangkit tegangan |
| `_makro.js` | `cerah` lautan awan sore, `mak` meja uji: kulit aluminium, sambungan + pita anyam, penampang tangki sayap, lapisan serat karbon + jaring, bekas gosong |

Catatan
- `k0`,`k1` di `petir()` = rentang cabang. Petir yang BERAKHIR di benda: 0.06–0.50 supaya cabangnya tidak menembus benda; yang BERAWAL di benda: 0.40–0.92.
- Atap & dinding hanggar tidak menjatuhkan bayangan; kalau tidak, seluruh pesawat gelap.
- Logam mulus dari dekat: `rm('plastic',{metalness:.9,k:[0,0,.1,0]})`; jenis `metal` terlihat seperti kulit jeruk pada jarak < 1 m.
- Kecepatan: ±55 frame/menit.
