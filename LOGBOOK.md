# Logbook eksperimen inpainting

Chelsea · 5054241010 · Visi Komputer · Minggu 16

## 20 Desember 2026 — Persiapan dan pengukuran

Saya mencoba Telea, LaMa dan MI-GAN pada pola sintetis 512 × 512 piksel di CPU Apple M4. Ketiganya berjalan dalam sekitar 2,45–2,47 detik secara keseluruhan setelah pemanasan. Saya menetapkan lima hipotesis sebelum menguji foto pribadi.

Saya memeriksa 10 pasang foto HEIC beserta EXIF. Setiap pasangan terdiri dari satu foto utama dan satu foto dengan kertas NRP dan tanggal. Kelompok struktur mencakup tangga, jendela dan pagar. Kelompok tekstur mencakup seprei, keset dan tanaman.

Saya menguji 10 foto pada mask 10%, 25% dan 40% dengan tiga metode. Hasilnya 90 rekonstruksi utama. Uji radius Telea pada mask 25% menghasilkan 50 pengukuran. Sepuluh hasil radius 3 sudah ada di eksperimen utama, sehingga jumlahnya 130 konfigurasi unik. Setiap konfigurasi diukur lima kali setelah pemanasan.

**Keputusan berikutnya.** Saya memilih satu kondisi per foto untuk membandingkan skor dengan pilihan responden. Nama metode dan foto acuan disembunyikan.

Bukti Git — `78f4472`, `9a313f2`, `8fead0c`, `55ecc88`, `4ca4db1`. [Tabel eksperimen](laporan/2026-12-20/)

## 21 Desember 2026 — Survei dan pengamatan visual

Saya membuat Google Forms dan merekap 11 respons lengkap. Dari 110 pilihan, LaMa memperoleh 74 suara, MI-GAN 35 dan Telea 1. Pada tangga dengan mask 40%, 10 orang memilih MI-GAN meskipun beberapa anak tangga hilang.

Saya mencoba notebook untuk satu foto dengan mask otomatis dan mask terpisah. Saya juga menyiapkan gambar perbandingan, bahan presentasi dan laporan.

**Keputusan berikutnya.** Saya membandingkan hasil tangga dengan acuan pada beberapa ukuran mask. Saya memilih motif keset dan garis sambungan keramik sebagai dua kasus tambahan.

Bukti Git — `895cbf4`, `e9c5c20`, `7f2d644`, `b32bd5b`. [Rekap survei](laporan/2026-12-21/suara.csv)

## 22 Desember 2026 — Analisis dan pemeriksaan hasil

Saya membandingkan area tengah 162 × 162 piksel yang sama pada tiga kondisi untuk setiap kasus. Pada tangga dan keset saya mengubah luas mask MI-GAN. Pada keramik saya mengubah radius Telea. Uji tambahan ini terpisah dari kriteria awal H1–H5.

Saya mencocokkan keputusan hipotesis dengan skor arsip. H1, H2 dan H4 didukung pada data uji. H3 dan H5 tidak didukung. Saya menyamakan angka pada laporan, presentasi dan galeri.

**Keputusan berikutnya.** Saya mempertahankan data awal sebagai arsip dan memisahkan hasil uji foto baru agar tabel eksperimen tetap konsisten.

Bukti Git — `57c642b`, `c92ddb2`, `6c47ef7`, `7278c27`, `aca747f`, `36399ce`. [Analisis](HIPOTESIS.md)

## 23 Desember 2026 — Uji foto baru dan rekaman

Saya menambahkan pilihan foto baru, posisi mask dan radius pada galeri lokal. Pengujian mencakup PNG, JPG dan HEIC. Notebook utama memuat perbandingan tiga metode, skor di area mask, grafik radius, survei dan tiga kasus gagal. Seluruh 19 tes otomatis lulus.

Saya merekam presentasi melalui Zoom. Versi awal berdurasi 10 menit 39 detik dan lebih banyak menampilkan slide. Saya merekam sesi kedua untuk memperlihatkan kode, gambar masukan, hasil pengisian dan analisis di notebook.

**Keputusan akhir.** Saya memakai 3 menit 12 detik pertama presentasi dan melanjutkan dengan rekaman notebook. Bagian pembahasan yang berulang tidak disertakan. Durasi akhir 7 menit 56 detik pada kecepatan asli.

Bukti Git — `5c57524`, `3bd94f0`, `6f1e732`, `f4e45b3`, `06bb4ba`. [Notebook](Demo%20CPMK.ipynb) · [Video](laporan/DEMO_RECORD_5054241010_8MENIT.mp4)
