# CPMK 4 · Image Inpainting

EA234503 Visi Komputer ITS · 5054241010 · Track I

## Berkas untuk presentasi

**[Cek yang belum selesai](STATUS_CPMK4.md)** sebelum mengumpulkan. Slide 10–12 masih memerlukan keputusan dan penjelasan pribadi.

- [PowerPoint 14 slide](presentation/CPMK4_5054241010.pptx) dan [versi PDF](presentation/CPMK4_5054241010.pdf)
- [Laporan berisi catatan Chelsea](laporan/Laporan_CPMK4_5054241010.pdf) dan [template awal](laporan/Template_Laporan_CPMK4_5054241010.pdf)
- [Penjelasan tiga kasus dan cara membaca angka H1–H5](laporan/2026-12-22/)
- [Notebook demo](Demo_CPMK4.ipynb) dan [panduan rekaman serta penjelasan kode](PANDUAN_DEMO.md)
- [Lembar latihan analisis](Latihan_Analisis.ipynb) dan [hasil 11 responden](laporan/2026-12-21/)

## Penugasan dari NRP

Tiga digit terakhir 010 dibaca dari kanan. D1 genap menentukan inpainting. D2 mod 3 = 1 menentukan model deep learning kedua, yaitu MI-GAN. D3 mod 3 = 0 menentukan mask persegi 10%, 25%, dan 40%. Lihat [hipotesis awal](HIPOTESIS.md), [logbook](LOGBOOK.md), dan [deklarasi AI](AI_DECLARATION.md).

## Demo di VS Code

Buka [Demo_CPMK4.ipynb](Demo_CPMK4.ipynb) dari folder proyek. Pilih kernel **CPMK4 Inpainting (Python 3.11)** atau interpreter `.venv/bin/python`. Model perlu tersedia di Mac sebelum presentasi. Klik **Run All** untuk latihan keramik. Sel survei memakai [rekap anonim](laporan/2026-12-21/suara.csv) tanpa perlu membuka Google Forms. Masukan baru tidak mengubah arsip eksperimen.

1. Saat menunggu giliran, jalankan bagian 1 untuk memuat bobot sekali.
2. Di bagian 2, isi `FOTO` dan `MASK` dengan lokasi berkas dari dosen. Jalankan sel dan pastikan area putih sesuai bagian yang ingin diisi. Bila hitam yang menandai lubang, pilih `BALIK = True`. Untuk latihan tanpa berkas mask, gunakan `MASK = None` dan ubah `PERSEN`.
3. Jalankan bagian 3 untuk membandingkan tiga metode dan zoom. Gunakan **Shift + Enter** untuk menjalankan satu sel.
4. Ubah `RADIUS` di bagian 4 dan jalankan hanya sel itu untuk membandingkan Telea dengan radius 3. Bagian 5 dan 6 hanya menampilkan hasil arsip.

Untuk instalasi baru, jalankan `./setup.sh`. Jika bobot dan dependensi eksperimen sudah ada, cukup jalankan `uv pip install --python .venv/bin/python -r requirements-demo.txt`. Opsional, daftarkan kernel bernama dengan `.venv/bin/python -m ipykernel install --user --name cpmk4-inpainting --display-name "CPMK4 Inpainting (Python 3.11)"`.

## Menjalankan eksperimen

Diuji dengan macOS Apple Silicon, Python 3.11, uv, curl dan shasum. Dari akar repositori lakukan instalasi sekali dengan internet. Skrip mengunduh bobot dan menyiapkan LPIPS. Model disimpan lokal di models/ dan diabaikan Git.

```bash
./setup.sh
source .venv/bin/activate
python run_all.py
```

Program memeriksa SHA-256 foto dan model, lalu membuat ulang hasil eksperimen. Proses penuh memakan beberapa menit karena satu pemanasan dan lima pengulangan untuk setiap konfigurasi. Hasil lama di results/ dapat tertimpa. Simpan salinan keluaran yang sudah dipakai untuk survei sebelum menjalankan ulang. Untuk menghitung ulang laporan dari inferensi yang sudah lengkap jalankan `python run_all.py --reports-only`. Pakai `python -m unittest discover -s tests -v` untuk tes lokal.

## Demo input baru

```bash
python demo.py --image data/raw/01_asli/05_tangga.heic --percent 40 --radius 3
python demo.py --image results/images/05_ref.png --mask results/images/mask_40.png --radius 7
```

Mask eksternal harus seukuran gambar sesudah orientasi EXIF. Putih (>127, atau 1 pada mask biner 0/1) menandai area hilang. Gunakan `--invert` jika lubang ditandai hitam. Untuk mask eksternal, program mempertahankan seluruh bingkai dengan padding ke persegi, lalu penskalaan ke 512 px. Untuk persentase otomatis, program menggunakan potongan tengah seperti eksperimen. Hasil berurutan di results/demo/comparison.png adalah input, Telea, LaMa dan MI-GAN. Radius hanya mengubah Telea. Demo tidak menganggap tersedia acuan pada input baru. Uji pola sintetis awal tetap tersedia lewat ./Benchmark.command.

## Data dan izin

- data/raw/01_asli berisi 10 foto HEIC asli. data/raw/02_5054241010 berisi foto bukti per nomor dengan kertas NRP dan tanggal. Hanya foto utama masuk ke eksperimen. Simpan repo privat karena memuat NRP dan EXIF.
- Pernyataan izin foto. Saya memotret sendiri seluruh data. Hanya saya yang terlihat, termasuk tangan yang memegang kertas NRP. Tidak ada orang lain yang memerlukan izin dalam foto ini.
- Foto kamera 3056 × 3056 disesuaikan orientasinya, dipotong persegi di tengah jika perlu, lalu diubah ke 512 × 512 dengan Lanczos. Salinan ini menjadi acuan. Gambar yang dimasukkan ke model sudah dihitamkan pada mask, dengan sisi round(512 × √rasio). Nilai aktual tersimpan di actual_percent.
- Kelompok tekstur adalah 02, 03, 10. Kelompok struktur adalah 05, 08, 09. Semua foto masuk agregat keseluruhan.

## Metode

1. Telea memakai cv.inpaint dengan fast marching dari tepi lubang dan radius dasar 3 px. Ablation pada 25% juga menguji radius 1, 5, 7 dan 9 px.
2. [LaMa](https://github.com/advimman/lama) menggabungkan konvolusi lokal dan pemrosesan Fourier untuk memanfaatkan konteks luas. Gunakan [ekspor FP32 Carve](https://huggingface.co/Carve/LaMa-ONNX) dengan RGB float 0–1 dan mask 1 untuk bagian kosong.
3. [MI-GAN](https://github.com/Picsart-AI-Research/MI-GAN) menggunakan generator encoder–decoder dengan skip connections untuk membawa fitur lintas skala dan cabang painting yang memperbarui keluaran RGB bertahap. Pelatihan memakai distilasi dari jaringan guru dan discriminator adversarial. Inferensi memakai generator dalam pipeline ONNX Places2 V2 dengan RGB uint8 dan mask terbalik (0 untuk bagian hilang). Pipeline ini juga melakukan blending di tepi. Area hilang tetap dikosongkan sebelum inferensi untuk mencegah kebocoran acuan.
4. Semua model memakai input rusak yang sama dan mempertahankan piksel di luar mask. ONNX Runtime CPU empat thread, seed 1010. Untuk tiap konfigurasi, gambar dari panggilan awal disimpan dan lima pengulangan berikutnya diukur. Median mencakup persiapan tensor dan komposit dalam fungsi predict. Muat model, baca file, ekspor dan skor di luar timer.

## Evaluasi dan lokasi hasil

| Berkas di results/ | Isi |
|---|---|
| index.html | Ringkasan lokal dengan tabel, galeri per foto, dan grafik. Buka dari folder results/ |
| images/ | Acuan, mask, input rusak, rekonstruksi PNG |
| timing.csv | Lima waktu mentah dan median detik per konfigurasi |
| metrics/main.csv | 90 baris dari 10 foto × 3 luas × 3 metode |
| metrics/summary.csv | Rata-rata metrik dan median waktu antarfoto per kelompok |
| metrics/ablation.csv dan radius.csv | 50 pengukuran Telea dan ringkasan, radius 3 memakai ulang baseline |
| metrics/device.json | Perangkat dan konfigurasi |
| plots/ablation.png | Grafik PSNR, SSIM dan LPIPS untuk wilayah mask |
| grids/ | 30 grid metode dan zoom 4× pada batas atas mask |
| survey/ | Materi [Google Forms dan rekap tanggapan](SURVEI.md) |

PSNR menggunakan 10 log10(255²/MSE) dalam RGB. SSIM menggunakan rata-rata peta per kanal, Gaussian σ 1,5, jendela 11 px dan kovariansi populasi. LPIPS v0.1 menggunakan SqueezeNet terkalibrasi dan RGB −1 hingga 1 dalam mode spasial. Sufiks full merata-ratakan seluruh citra. Sufiks mask memilih hanya piksel lubang dari peta yang sama termasuk konteks sekitar batas. Metrik spasial dapat dipengaruhi tetangga di luar mask. PSNR dan SSIM lebih tinggi berarti lebih dekat ke acuan, LPIPS lebih rendah berarti lebih dekat secara perseptual.

## Latihan membaca gambar dan metrik

Buka [Latihan_Analisis.ipynb](Latihan_Analisis.ipynb) di VS Code. Bagian A menampilkan tiga contoh awal dengan zoom 4×. Pada bagian **Coba cek dugaanmu tentang mask 10%**, bandingkan foto tangga pada 10%, 25% dan 40% dengan acuan tanpa perlu menjalankan ulang eksperimen. Untuk memilih gambar lain, jalankan dua sel persiapan lalu ubah pemanggilan `lihat("05", 40)` sesuai nomor foto dan ukuran mask. Untuk mengganti gambar diperlukan folder lokal `results/grids/` dari eksperimen. Pada salinan baru yang belum memiliki folder itu, lihat dulu gambar yang sudah tersimpan di notebook sebelum menjalankan ulang sel gambar.

Bagian B menghitung ulang tabel dari arsip 20 Desember tanpa menjalankan inferensi. H3 menggunakan selisih berpasangan per foto sebelum perataan, H4 menggunakan median antarfoto, dan H5 menampilkan lima radius pada kelompok tekstur. Bagian C membandingkan bagian tengah yang sama pada tangga, keset dan keramik. Periksa catatan awal pada bagian A dan B, lalu tulis alasan dan keputusan sendiri. Simpan [hipotesis awal](HIPOTESIS.md) apa adanya.

## Penyelesaian tugas

[Rekap survei 21 Desember](laporan/2026-12-21/) memuat 11 respons lengkap dan 110 suara. Gunakan count_votes.py untuk memperbarui hitungan lokal dari ekspor lengkap. Mahasiswa menulis sendiri perbandingan hipotesis, interpretasi grafik, dan pembahasan sedikitnya tiga kegagalan dengan gambar, zoom, teori, serta perbaikan. Rekam video maksimal 8 menit. Presentasi 14 slide memakai template ITS 2027 dari Chelsea. Panduan tugas menyebut IF_PPT_Template_1 sehingga kesesuaian template masih perlu dikonfirmasi. Untuk tanggal hipotesis gunakan `git log --diff-filter=A --format='%h %aI' -- HIPOTESIS.md`.

Arsip [pengukuran 20 Desember 2026](laporan/2026-12-20/) menyimpan tabel dan grafik dari pengujian awal. Folder results/ berisi keluaran lokal yang bisa dibuat ulang. ZIP untuk Google Forms di results/survey/gambar_google_forms.zip hanya memuat 10 gambar pertanyaan.
