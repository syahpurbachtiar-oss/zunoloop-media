# etoll-tanpa-baterai — Kartu tolmu nggak punya baterai, tapi bisa ngobrol sama gerbang tol (Gerbang Tol Otomatis Jasa Marga)

Dikumpulkan 4 Des 2026. Satu fasilitas: **Gerbang Tol Otomatis (GTO) jalan tol Jasa Marga** dengan pembaca kartu e-toll (kartu Mandiri e-toll, standar kartu nirkontak 13,56 MHz). Cara kerja kartu nirkontak = standar ISO/IEC 14443 yang dipakai kartu ini.

## Sumber
1. Wikipedia/AARoads, "E-Toll (Indonesia)" — kartu diterbitkan Bank Mandiri bekerja sama dengan Jasa Marga, CMNP, Marga Mandala Sakti; memakai sistem RFID. https://wiki.aaroads.com/wiki/E-Toll_(Indonesia)
2. Hukumonline (BPJT) — tapping kartu kurang dari 3 detik, tunai bisa lebih dari 7 detik apalagi ada kembalian. https://www.hukumonline.com/berita/a/mengintip-persiapan-penerapan-kebijakan-e-toll-lt59f70ed243358/?page=3
3. Wikipedia "Near-field communication" — 13,56 MHz, jarak umumnya 10 cm atau kurang. https://en.wikipedia.org/wiki/Near-field_communication
4. USPTO paten 8442796 — arus bolak-balik di kumparan pembaca membuat medan elektromagnetik yang menginduksi arus di antena kartu; kartu mengubahnya jadi tegangan DC lewat dioda penyearah untuk menyalakan sirkuitnya; jangkauan ISO 14443 sampai 10 cm.
5. USPTO paten 9004360 — pembaca mengirim data dengan modulasi amplitudo; kartu menjawab dengan memodulasi beban (load modulation) yang dideteksi antena pembaca; medan dipakai untuk daya sekaligus data.
6. arXiv 2302.08992 — kartu proximity tidak punya baterai, diberi daya oleh pembaca lewat medan EM; frekuensi 13,56 MHz.
7. UNESA Teknik Elektro, "NFC" — tag pasif tidak punya sumber daya, bergantung energi dari pembaca. https://teknikelektro.ft.unesa.ac.id/post/nfc-near-field-communication

## Tabel fakta
| fakta | angka/nama | lokasi | sumber # |
|---|---|---|---|
| Kartu e-toll diterbitkan Bank Mandiri bersama operator tol, sistem RFID | kartu nirkontak | GTO Jasa Marga | 1 |
| Tap kartu vs tunai | <3 detik vs >7 detik | GTO Jasa Marga | 2 |
| Kartu tidak punya baterai, diberi daya oleh pembaca | tanpa baterai | GTO Jasa Marga | 6, 7 |
| Frekuensi medan pembaca | 13,56 MHz | GTO Jasa Marga | 3, 6 |
| Jarak kerja | ≤10 cm | GTO Jasa Marga | 3, 4 |
| Medan pembaca menginduksi arus di lilitan antena kartu | induksi | GTO Jasa Marga | 4 |
| Arus bolak-balik disearahkan (dioda) jadi listrik DC untuk chip | penyearah | GTO Jasa Marga | 4 |
| Pembaca mengirim perintah dengan mengubah kuat medan (modulasi amplitudo) | ASK | GTO Jasa Marga | 5 |
| Kartu menjawab dengan mengubah beban antenanya (load modulation), tanpa pemancar sendiri | load modulation | GTO Jasa Marga | 5 |

Kenyataan yang berlawanan dugaan: penonton mengira kartu punya baterai/memancar sendiri; kenyataannya listriknya "dipinjam" dari medan pembaca dan jawabannya hanya mengubah beban (K5–K11).

## Tabel fakta visual
| benda | warna/material/bentuk asli | ukuran asli | sumber |
|---|---|---|---|
| Kartu e-toll | kartu plastik ukuran kartu bank (ID-1), di dalamnya lilitan antena tembaga melingkar di tepi + chip kecil | 85,6 × 54 × 0,76 mm | 4, ISO 7810 |
| Pembaca GTO | kotak di tiang setinggi jendela mobil dengan bidang tempel bertanda kartu | — | 2 |
| Gardu/GTO | kanopi lebar, pulau gardu beton, palang otomatis merah-putih | — | 2 |
| Mobil | sedan umum | ±4,5 m | — |
