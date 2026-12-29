# kereta-rem-gempa (30 Des 2026) — kereta cepat, pemandangan luar, peta relief

Contoh gaya realistis (R38) untuk benda BESAR dan pemandangan. `python3 build.py` menyatukan bagian jadi `scene.html`; taruh `kit/` dan `node_modules` di folder kerja.

| Berkas | Isi yang bisa dipakai lagi |
|---|---|
| `_kereta.js` | `TR` rangkaian kereta (moncong, gerbong, bogie, pantograf, livery karangan sendiri), `kulit()` titik di kulit moncong |
| `_jalur.js` | `langit(scene,{awan})` langit + awan prosedural, `envLangit` peta lingkungan dari langit itu, set `luar`: jembatan beton, rel, tiang listrik, sawah, rumah, hutan sugi (`SUGI`), bukit, gunung salju. `jalan(s)` menggulung dunia (kereta diam), `TRX(x)` menggeser kereta |
| `_set2.js` | set `peta`: relief dari koordinat asli + laut + garis jalur + cincin gempa (`petaSt`), set `pantai` (laut berombak, sensor), set `kolam` (riak air dihitung, daun ikut naik turun) |
| `_set3.js` | set `gardu` (pemutus listrik membuka + busur api), set `roda` (bogie, cakram rem, besi L), kabin masinis + layar laju, ruang penumpang, stasiun |
| `_orang.js` | masinis duduk memegang tuas (`p_masinis`), penumpang duduk (`m_duduk`) |

Catatan
- Isian lembut `isi(a,b)` hanya menyala di shot interior; di luar mati.
- Kecepatan: ±30-35 frame/menit.
