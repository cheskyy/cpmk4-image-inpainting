# Evaluasi visual

Sebelas responden memilih satu hasil yang paling realistis dari tiga gambar per soal. Nama metode dan foto acuan tidak ditampilkan. Urutan A/B/C diacak per soal dengan seed 1010 dan sama untuk seluruh responden.

| Mask | Nomor foto |
|---|---|
| 10% | 01, 04, 07 |
| 25% | 02, 03, 06, 10 |
| 40% | 05, 08, 09 |

Setiap foto muncul sekali. Karena objeknya berbeda, hasil survei tidak bisa dipakai untuk mengukur pengaruh luas mask saja.

Dari [110 suara](laporan/2026-12-21/suara.csv), LaMa mendapat 74, MI-GAN 35 dan Telea 1. Data mentah responden tidak disimpan di Git.

## Rekap

Skrip mencocokkan kolom Q01–Q10 dengan kunci urutan metode. Hasilnya tersimpan di `results/survey/suara.csv`.

```bash
python count_votes.py "$HOME/Downloads/Survei Visi Komputer (Jawaban).xlsx"
# atau
python count_votes.py "/lokasi/tanggapan.csv"
# atau
python count_votes.py "/lokasi/tanggapan.zip"
```
