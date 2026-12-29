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
