# airbag-30-milidetik (2 Jan 2027) — boneka uji, kantong udara simulasi, mobil hatchback, kereta uji

`python3 build.py` menyatukan bagian jadi `scene.html`; taruh `kit/` dan `node_modules` di folder kerja.

| Berkas | Isi yang bisa dipakai lagi |
|---|---|
| `_ruang.js` | `aula()` = gedung uji (dinding panel, rangka atap, lampu film, lajur kuning); `kameraUji()`, `papanUkur()`; tembok beton berpelat; kereta uji (kursi + setir di rangka baja); papan waktu `waktu(ms)`; `sabuk()` (ikut pose boneka) & `sabukTegang()` (orang diam, di atas lipatan baju); `asap()` = gumpalan gas; lubang pembuangan yang menempel di verteks kain; galon; pita ukur |
| `_makro.js` | `potongan()` = benda putar terbelah dua dengan muka potong; `inflator()` (penyulut, tablet, saringan); modul setir terbelah; sensor rol-pegas `sensor().userData.set(0..1)`; papan sirkuit + kapasitor; aki kabel putus; kabel pita spiral `atur(rad)`; cawan tablet + koin; kawat pijar; tabung ukur; roket bahan bakar padat |
| `_shots.js` | 40 shot; `kant(ms,{f})` = boneka + bantal + tutup setir pada milidetik itu; `bebas(ms)` = bantal tanpa orang; `bon(f)`; `gas()`, `debu()` |

Catatan
- Kerangka SOPIR: kaki y=0, depan +z, kiri orang = +x. Kerangka MOBIL: y=0 tanah, sopir di (-.36,.27,0) (setir kanan).
- Urutan bikin ulang: `tools/realis/orang/boneka.py` + `sopir.py` → `airbag.py` (butuh m_boneka) → `mobil.py` (kursi dicetak dari bentuk badan).
- Kamera dari luar kaca depan: `CAR.kacaDepan(false)`, kalau tidak pantulan kaca jadi bercak putih.
- Kecepatan ±42 frame/menit.
