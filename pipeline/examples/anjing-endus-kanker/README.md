# anjing-endus-kanker (1 Jan 2027) — labrador berbulu, roda 8 lengan, penampang hidung

`python3 build.py` menyatukan bagian jadi `scene.html`; taruh `kit/` dan `node_modules` di folder kerja.

| Berkas | Isi yang bisa dipakai lagi |
|---|---|
| `_ruang.js` | `ruang(w,d,h,warna,{dado,lampu})` + `jendela()`; `roda()` alat 8 lengan; `pot()`, `vialG()`; sekat; `clicker()`; orang (pelatih, pencium, dokter + topi kain + stetoskop); `cium()`, `keliling()`, `tatap()` = menaruh anjing tepat di pot; klinik; gudang ribuan sampel; dua kolam olimpiade + sendok gula |
| `_makro.js` | `arus()` butiran bau/udara; meja lab; penampang kepala `MB` (`kit/potong.*`, jalur `NAPAS` & `CIUMR`); kertas tes; baki hasil uji + `tanda()`; hidung elektronik; tong limbah; laci pembeku; meja komputer + layar |
| `_shots.js` | 44 shot; `KT(i,dry,r,f,y,dF,dY,fov)` & `KK(s,…)` = kamera relatif hidung anjing |

Catatan
- Anjing selalu menghadap +x lokal; kiri anjing = −z lokal; putaran roda = berlawanan jarum jam, pusat roda di kiri anjing.
- Hidung ditaruh dengan `cium(d,t,[x,y,z],ry,opsi)`: leher dicari sendiri supaya tingginya pas, lalu badan digeser. Jangan menaruh badan dulu baru menebak lehernya.
- Butiran bau berwarna: pancaran jangan > 2, kalau tidak jadi putih.
- Kecepatan: ±45 frame/menit.
