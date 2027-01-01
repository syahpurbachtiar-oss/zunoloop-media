# Alat model realistis (R37/R38)

Hasil jadinya sudah ada di `pipeline/kit/` (`horse.*`, `orang/*`, `env/*`). Folder ini hanya dipakai kalau perlu hewan atau pose BARU.

**Hewan** (`sdf.c`, `horse.py`, `export.py`, `look.py`)
1. `gcc -O3 -march=native -ffast-math -shared -fPIC -fopenmp sdf.c -o sdf.so -lm`
2. Salin `horse.py`, ubah daftar tulang/otot (elipsoid + tabung, satuan meter).
3. Cek bentuk dengan `look.py` dari samping, depan, 3/4 sebelum ekspor.
4. `OUT=<folder kit> python3 export.py` → `horse.bin/json` (jala + bobot tulang) + `horse_sdf.bin/json` (bidang jarak untuk `COL.hewan`).

**Orang** (`orang/petugas.py`, badan MakeHuman CC0 + kain disimulasikan)
1. Sparse checkout `makehumancommunity/makehuman` ke `/home/claude/aset/makehuman` (path di `mh.py`), `pip install rtree trimesh`.
2. `gcc -O3 -march=native -ffast-math -shared -fPIC cloth.c -o cloth.so -lm`
3. `OUT=<folder kit>/orang/ python3 petugas.py Psuntik` (juga `Pperah`, `Pdiri,Plambai`, `Mbaring`).
4. Pegangan benda dihitung `cubit()`; target jari menembus benda < 2 mm (dicetak di akhir).

**Lisensi**: badan MakeHuman CC0; peta lingkungan `kit/env/*.exr` CC0 dari paket npm `@pmndrs/assets`.

**Anjing labrador** (`dog.py`, `dog_export.py`, `potong.py`; dibuat 1 Jan 2027)
- Salin `dog.py`, `dog_export.py`, `sdf.so` ke satu folder; `OUT=<folder kit> HH=.0019 python3 dog_export.py` → `dog.bin/json` + `dog_sdf`. Kaki bertulang (IK), ekor, telinga, cermin hidung terpisah, cakar, kumis.
- `OUT=<folder kit> python3 potong.py` → `potong.jpg/_a.jpg/.bin/.json` = penampang tengah kepala (otak, konka, ruang bau, lidah, tulang) dari bentuk pahatan yang sama.
- Hewan berbulu pendek lain: contoh cara mengubah daftar tulang + warna ada di dua berkas itu.

**Pose orang baru** (`petugas.py`): `Pklik` (berdiri memegang clicker), `Pcium` (botol kecil di depan hidung), `Mdokter` (sipil baju putih; rambutnya jarang di tengkuk, tutup dengan topi kain seperti di contoh anjing). `Wdokter`/`bob` jangan dipakai dekat: rambut menutup muka.
