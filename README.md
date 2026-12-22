# Perbandingan Telea, LaMa dan MI-GAN

**Chelsea · 5054241010** &nbsp; · &nbsp; Visi Komputer ITS (EA234503) · CPMK 4 · Track I

Seberapa mirip hasil pengisian bagian foto yang hilang dengan foto asli? Saya membandingkan tiga metode pada **10 foto pribadi** dengan mask persegi di tengah seluas 10%, 25% dan 40%. Setiap foto berukuran 512 × 512 piksel.

[Presentasi PowerPoint](presentation/CPMK4_5054241010.pptx) · [Slide PDF](presentation/CPMK4_5054241010.pdf) · [Laporan PDF](laporan/Laporan_CPMK4_5054241010.pdf) · [Notebook demo](Demo_CPMK4.ipynb)

![Seprei dengan mask 25 persen. Kolom dari kiri menunjukkan input, Telea, LaMa, MI-GAN dan acuan.](laporan/galeri/02_25.jpg)

*Seprei, mask 25%.* Baris bawah memperbesar area di dalam kotak kuning 4 kali. Perhatikan bagaimana tiap metode menyambung garis merah dan putih.

## Mulai dari sini

| Tujuan | Buka |
|---|---|
| Melihat 30 perbandingan tanpa menjalankan model | [Galeri HTML](laporan/index.html). Setelah repo diunduh, buka berkas ini di peramban. Di Mac, jalankan `open laporan/index.html`. |
| Menyiapkan demo | [Panduan demo 7 menit](PANDUAN_DEMO.md) dan [notebook interaktif](Demo_CPMK4.ipynb). Pilih kernel **CPMK4 Inpainting (Python 3.11)**. |
| Menjelaskan hasil | [Hipotesis dan jawaban](HIPOTESIS.md), [tiga kasus gagal](laporan/2026-12-22/) dan [latihan analisis](Latihan_Analisis.ipynb). |
| Mengulang eksperimen | [Panduan teknis](PANDUAN_TEKNIS.md) dan [kode pemrosesan](src/). |
| Menyiapkan pengumpulan | [Daftar pemeriksaan](STATUS_CPMK4.md), [logbook](LOGBOOK.md) dan [deklarasi AI](AI_DECLARATION.md). |

## Hasil utama

H1, H2 dan H4 didukung pada data uji. H3 dan H5 tidak didukung. Angka SSIM yang lebih tinggi dan LPIPS yang lebih rendah menunjukkan hasil yang lebih mirip dengan foto asli menurut masing-masing metrik.

| Uji | Hasil |
|---|---|
| H1 · Struktur, mask 40% | Pada tiga foto, rata-rata SSIM LaMa 0,5551, Telea 0,4463 dan MI-GAN 0,3361. Selisih terbesar ada pada pagar. |
| H2 · Tekstur, mask 25% | MI-GAN memiliki LPIPS lebih rendah pada tiga foto bertekstur. Rata-ratanya 0,4242, sedangkan Telea 0,6147. |
| H3 · Mask 10% ke 40% | SSIM MI-GAN turun 0,037810 dan Telea 0,036770. Selisihnya hanya 0,001040. |
| H4 · Kecepatan | Telea paling cepat pada ketiga ukuran mask di CPU M4, disusul MI-GAN dan LaMa. |
| H5 · Radius Telea | Pada tiga foto bertekstur dengan mask 25%, SSIM naik dari 0,426958 pada radius 3 menjadi 0,429596 pada radius 9. |

**Survei.** Dari 110 pilihan oleh 11 responden, LaMa mendapat 74 suara, MI-GAN 35 dan Telea 1. Responden memilih hasil yang terlihat paling alami tanpa melihat acuan. Pada [foto tangga](laporan/galeri/05_40.jpg), 10 orang memilih MI-GAN walaupun sebagian tangga hilang. [Cara survei](SURVEI.md) · [Rekap suara](laporan/2026-12-21/suara.csv)

## Metode

Tiga digit terakhir NRP dibaca dari kanan. D1 = 0 menentukan inpainting, D2 = 1 menentukan perlunya satu model tambahan dan D3 = 0 menentukan mask persegi. Saya memilih MI-GAN sebagai model tambahan.

- **Telea** mengisi bagian yang hilang dari tepi ke tengah memakai warna piksel sekitar.
- **LaMa** menggunakan pola lokal dan informasi dari bagian gambar yang berjauhan.
- **MI-GAN** memanfaatkan pola yang dipelajari saat pelatihan untuk memperkirakan isi bagian yang hilang.

## Data dan izin

Saya memotret sendiri semua foto. Hanya saya yang terlihat, termasuk tangan yang memegang kertas NRP. Setiap foto utama memiliki satu foto pendamping dengan NRP dan tanggal. Hanya 10 foto utama masuk perhitungan. Repositori ini privat karena menyimpan foto asli beserta EXIF dan NRP.

| Folder | Isi |
|---|---|
| [data/raw](data/raw/) | Sepuluh pasang foto HEIC. |
| [laporan](laporan/) | Laporan, [template awal](laporan/Template_Laporan_CPMK4_5054241010.pdf), galeri dan [arsip pengukuran](laporan/2026-12-20/). |
| [presentation](presentation/) | PowerPoint dan PDF berisi 14 slide. |
| [src](src/) dan [tests](tests/) | Kode eksperimen dan pengujiannya. |
| `results/` dan `models/` | Keluaran eksperimen dan bobot model di komputer lokal. |

## Menjalankan eksperimen dari awal

Di macOS Apple Silicon dengan Python 3.11 dan uv, jalankan dari folder proyek. Proses ini mengunduh model dan menulis ulang hasil lokal di `results/`. Arsip dalam `laporan/` tetap tersimpan.

```bash
./setup.sh
source .venv/bin/activate
python run_all.py
```
