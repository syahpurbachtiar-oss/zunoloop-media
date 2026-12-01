# mrt-presisi — Kereta MRT Jakarta berhenti pas di depan pintu peron (CBTC + ATO)

Dikumpulkan 2 Des 2026 (run harian). Satu fasilitas: **MRT Jakarta lintas Utara–Selatan fase 1, stasiun bawah tanah dengan pintu tepi peron** — kereta & stasiun digambar generik (tanpa logo); tidak ada tokoh nyata.

## Sumber
1. Berita Jakarta — PT MRT Jakarta memakai CBTC buatan Jepang; CBTC = kendali kereta berbasis komunikasi radio; fungsi deteksi kereta & proteksi bila terlalu cepat; radio di jalur & di kereta tersambung ke OCC. https://m.beritajakarta.id/en/read/26894/PT%20MRT%20Jakarta%20to%20Use%20CBTC%20Signaling%20System
2. CNBC Indonesia (2018) — kereta dioperasikan otomatis; "tingkat akurasi sangat tinggi … kalau enggak, pintu tidak akan terbuka". https://www.cnbcindonesia.com/news/20181228074912-4-48279/keretamrt-jakarta-like-playstation
3. Republika (2019) — dalam kondisi normal masinis stand by, tugasnya menutup dan membuka pintu; OCC mengatur jadwal hingga buka-tutup pintu peron. https://news.republika.co.id/berita/pojbq6366/mrt-jakarta-terapkan-sistem-kendali-terpusat
4. Urban rail report (C. Moore) — 13 stasiun (6 bawah tanah), rangkaian 6 kereta Nippon Sharyo, aliran atas, peron berpintu. https://urbanrail.net/as/id/jaka/Jakarta%20urban%20rail%20report_CMoore.pdf
5. Wikipedia CBTC (IEEE 1474) — lokasi kereta resolusi tinggi, komunikasi dua arah kontinu; moving block: blok terlindung bergerak bersama & di belakang kereta. https://en.wikipedia.org/wiki/Communications-based_train_control
6. Thales — posisi kereta CBTC konvensional dari peta jalur + tag transponder di rel + odometer roda. https://WWW.THALESGROUP.COM/en/worldwide/transport/news/autonomy-urban-world
7. Paten US10710621 — transponder (balise) di rel sebagai titik acuan (presisi ≤1 m); di antara transponder posisi dihitung dari sensor putaran roda. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10710621
8. Paten US12466452 — ATO menghitung jarak ke titik henti real time dan mengatur traksi & rem untuk berhenti otomatis. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12466452
9. Paten US8224511 — dengan pintu tepi peron, pintu kereta harus lurus dengan pintu peron; rem terlalu keras/lemah → pintu meleset. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/8224511
10. detikINET — GoA level 2: hanya penutupan & pembukaan pintu yang dioperasikan masinis. https://inet.detik.com/cyberlife/d-6900130/apa-itu-sertifikasi-goa-level-3--teknologi-ctbc-di-lrt-jabodebek

## Tabel fakta
| fakta | angka/nama | lokasi | sumber # |
|---|---|---|---|
| Rangkaian 6 kereta, 13 stasiun | 6 / 13 | MRT Jakarta fase 1 | 4 |
| Persinyalan CBTC buatan Jepang, komunikasi radio ke OCC | CBTC | MRT Jakarta fase 1 | 1 |
| Posisi: transponder di rel + hitung putaran roda | — | MRT Jakarta fase 1 | 6, 7 |
| ATO mengatur tenaga & rem berdasarkan jarak ke titik henti | — | MRT Jakarta fase 1 | 8 |
| ATP: proteksi bila terlalu cepat | — | MRT Jakarta fase 1 | 1 |
| Moving block: blok terlindung ikut bergerak di belakang kereta | — | MRT Jakarta fase 1 | 5 |
| Pintu kereta harus lurus dengan pintu peron; kalau tidak akurat pintu tidak terbuka | — | MRT Jakarta fase 1 | 2, 9 |
| GoA2: masinis standby, buka-tutup pintu, operasi manual bila perlu | — | MRT Jakarta fase 1 | 2, 3, 10 |

**Kenyataan berlawanan dugaan (R23):** yang mengerem & berhenti presisi bukan masinis, tapi komputer ATO yang tahu jarak ke titik henti dari transponder + putaran roda; masinis tetap ada untuk mengawasi dan pintu.

## Fakta visual
| benda | warna/material/ukuran |
|---|---|
| kereta | badan stainless perak, garis biru tua, depan rata dengan kaca gelap, 4 pintu per sisi per kereta, ±20 m per kereta, lebar ±2,9 m |
| peron bawah tanah | lantai granit abu, pintu tepi peron kaca setinggi plafon dengan rangka abu-abu, panel pintu geser |
| terowongan | beton abu gelap melengkung, rel di bantalan beton, kabel di dinding, lampu kecil |
| transponder | kotak kuning/oranye pipih di tengah antara dua rel |
| antena radio | panel/antena kecil di dinding terowongan, kabel ke kotak |
| pusat kendali (OCC) | ruang gelap, layar besar diagram jalur, meja operator |
