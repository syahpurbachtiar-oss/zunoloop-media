# jam-hp-atom — Jam HP-mu diam-diam disamain sama jam atom (rantai NTP ke jam atom cesium SNSU-BSN, Serpong)

Dikumpulkan 4 Des 2026. Satu sistem: **rantai sinkronisasi waktu NTP yang berujung di jam atom; di Indonesia, jam atom cesium Laboratorium Waktu & Frekuensi SNSU-BSN, Kawasan PUSPIPTEK Serpong (UTC(IDN))**. Cara HP mengambil waktu = Android SNTP (dokumentasi resmi Android).

## Sumber
1. Jurnal Instrumentasi BSN, "Development of Official Indonesia Standard Time…" — BSN mengembangkan waktu standar resmi UTC(IDN) sebagai Waktu Standar Indonesia; tiap negara punya UTC(k). https://jurnalinstrumentasi.bsn.go.id/index.php/ji/article/view/242
2. Jurnal Instrumentasi (garuda) — UTC(IDN) berkontribusi pada perhitungan UTC dunia; sinyal 1 pulsa per detik dari jam atom cesium dipakai sebagai sinyal standar. https://garuda.kemdiktisaintek.go.id/documents/detail/2522903
3. BIPM Time Services 2025 — SNSU-BSN, Kawasan PUSPIPTEK Gedung 420, Serpong, Tangerang. https://webtai.bipm.org/ftp/pub/tai/annual-reports/bipm-annual-report/TIMESERVICES/timeservices_2025.pdf
4. Scite (Boynawan) — sinkronisasi ke standar dapat lewat server NTP ntp.bsn.go.id.
5. Eksakta UNP — definisi detik: 9.192.631.770 getaran atom cesium; jam atom cesium = standar primer waktu & frekuensi. https://eksakta.ppj.unp.ac.id/index.php/eksakta/article/download/241/119/917
6. Android Open Source Project, "Network time detection" — Android memakai SNTP (lewat UDP) untuk mengambil waktu; kueri sekitar sekali sehari (interval 18 jam); server bawaan time.android.com; latensi jaringan sumber utama ketidakakuratan. https://source.android.com/docs/core/connect/time/network-time-detection
7. Android Open Source Project, "Time source" — Android 12+ mengutamakan NTP di atas NITZ (waktu dari jaringan seluler) karena lebih akurat; NITZ dipakai bila NTP tak tersedia. https://source.android.com/docs/core/connect/time-source
8. Wikipedia "Network Time Protocol" — klien menghitung selisih waktu (offset) dan waktu pulang-pergi (round-trip delay) dari empat cap waktu. https://en.wikipedia.org/wiki/Network_Time_Protocol
9. BMKG, "Tanda Waktu Nasional" — WIB = UTC+7; layanan sinkronisasi ntp.bmkg.go.id. https://www.bmkg.go.id/tanda-waktu

## Tabel fakta
| fakta | angka/nama | lokasi | sumber # |
|---|---|---|---|
| Waktu standar Indonesia dari jam atom cesium | UTC(IDN) | SNSU-BSN Serpong | 1, 2, 3 |
| Satu detik = getaran atom cesium | 9.192.631.770 | SNSU-BSN Serpong | 5 |
| Server NTP waktu standar | ntp.bsn.go.id | SNSU-BSN Serpong | 4 |
| HP Android menanyakan waktu ke server lewat internet (SNTP) | SNTP | SNSU-BSN Serpong | 6 |
| Kira-kira sekali sehari | ±18 jam | SNSU-BSN Serpong | 6 |
| Cap waktu kirim & terima → hitung waktu pulang-pergi & selisih | 4 cap waktu | SNSU-BSN Serpong | 8 |
| Latensi jaringan sumber utama ketidakakuratan | — | SNSU-BSN Serpong | 6 |
| Tanpa internet: waktu dari jaringan seluler (NITZ) | NITZ | SNSU-BSN Serpong | 7 |
| WIB = UTC+7 | +7 jam | SNSU-BSN Serpong | 9 |

Kenyataan yang berlawanan dugaan: HP tidak "punya" jam akurat sendiri — kristal di dalamnya melenceng, lalu dikoreksi dari server yang rantainya berujung di jam atom (K2–K4).

## Tabel fakta visual
| benda | warna/material/bentuk asli | ukuran asli | sumber |
|---|---|---|---|
| Jam atom cesium | kotak rak logam abu dengan panel depan & layar kecil | ±0,5 × 0,15 × 0,5 m | 2 |
| Laboratorium | ruangan bersih, rak instrumen, layar jam digital | — | 3 |
| Server NTP | rak server dengan lampu indikator | — | 4 |
| HP | ponsel menampilkan jam | — | 6 |
