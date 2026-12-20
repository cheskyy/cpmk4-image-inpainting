# CPMK 4 · Image Inpainting
EA234503 Visi Komputer ITS · NRP 5054241010 · Track I

Tiga digit terakhir 010 dibaca dari kanan. D1 = 0 (genap) menentukan inpainting. D2 = 1 memberi sisa 1 saat dibagi 3, sehingga MI-GAN dipilih sebagai model kedua untuk mendampingi LaMa dan Telea. D3 = 0 menetapkan mask persegi seluas 10%, 25%, dan 40%.

## Uji teknis
Jalankan dari akar repositori di macOS Apple Silicon dengan uv, curl, dan shasum. Instalasi pertama memerlukan internet. Skrip membuat Python 3.11 di lingkungan virtual proyek dan memeriksa SHA-256 model.

```bash
./setup.sh
./Benchmark.command --runs 1
```

Tanpa argumen gambar, program menggunakan pola sintetis. Folder trial/ berisi grid (input, Telea, LaMa, MI-GAN) dan times.csv dalam detik. Putaran 0 untuk pemanasan. Gunakan --out dengan nama baru agar hasil lama tetap ada.

```bash
./Benchmark.command --image foto.jpg --mask mask.png --radius 7 --runs 1 --out trial/custom
```

Gunakan gambar dan mask dengan dimensi serta orientasi yang sama. Putih menandai area hilang. Benchmark mengubah ukuran masukan ke 512 × 512 sehingga foto nonpersegi dapat terdistorsi. Ini uji teknis awal. Pipeline evaluasi run_all.py dan metrik kualitas belum dibuat.

## Susunan proyek
| Lokasi | Isi |
|---|---|
| data/raw/ | Foto asli dan frame pendamping dengan EXIF utuh |
| data/processed/, data/masks/ | Salinan kerja dan mask |
| models/ | Bobot lokal [LaMa FP32](https://huggingface.co/Carve/LaMa-ONNX) dan [MI-GAN](https://github.com/Picsart-AI-Research/MI-GAN) |
| src/, tests/ | Modul eksperimen dan pengujian yang akan dibuat |
| results/ | images, grids, metrics, plots, survey |
| presentation/ | Presentasi IF_PPT_Template_1 dalam PPTX dan PDF |

## Foto dan izin
Siapkan minimal 10 pasangan di data/raw/, misalnya 01.jpg dan 01_nrp.jpg sampai 10.jpg dan 10_nrp.jpg. Pertahankan format asli. Ambil frame pendamping di lokasi sama dengan kertas NRP dan tanggal. Siapkan minimal dua area bertekstur dan satu struktur yang terpotong mask besar. File eksternal hanya untuk pembanding dengan awalan ext_.

Status izin belum diisi karena foto belum terkumpul. Sebelum menyerahkan, catat apakah ada orang yang terlihat dan konfirmasikan izin mereka jika ada. Git sementara mengabaikan data dan hasil untuk melindungi NRP serta EXIF. Saat pengumpulan, pastikan dosen mendapat akses terbatas ke data/raw/ lengkap di repo privat. Bobot model tetap dikecualikan.

## Catatan proses
Baca [hipotesis](HIPOTESIS.md), [logbook](LOGBOOK.md), dan [deklarasi AI](AI_DECLARATION.md). Gunakan tanggal commit awal hipotesis untuk slide 4.

```bash
git log --diff-filter=A --format='%h %aI' -- HIPOTESIS.md
```
