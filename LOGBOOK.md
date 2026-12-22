# Logbook eksperimen inpainting

**Chelsea · 5054241010 · Minggu 16 · 20–22 Desember 2026**

| Tanggal | Kegiatan | Bukti di Git |
|---|---|---|
| 20 Desember | Uji perangkat, hipotesis, foto dan eksperimen | `78f4472`, `9a313f2`, `8fead0c`, `55ecc88`, `4ca4db1` |
| 21 Desember | Survei, demo, pengamatan tangga dan presentasi | `895cbf4`, `e9c5c20`, `7f2d644`, `b32bd5b`, `2d655ea` |
| 22 Desember | Catatan awal H1–H5 dan pemeriksaan materi | `2940c63` dan catatan pemeriksaan di bawah |

## 20 Desember 2026 · Persiapan
- Pembacaan NRP menghasilkan Track I. Dipilih Telea, LaMa FP32, dan MI-GAN Pipeline V2 pada CPU Apple M4 dengan memori 16 GB.
- Uji teknis awal memakai pola sintetis 512 × 512. Median total tiga metode sekitar 2,45–2,47 detik untuk tiap ukuran mask setelah pemanasan. Uji pola sintetis belum mengukur kualitas pada foto pribadi.
- Repositori lokal dibuat dan lingkungan Python 3.11 dipisahkan di dalam proyek. Kedua checksum cocok. Uji ulang pola sintetis dengan mask bebas berhasil.
- Langkah berikutnya adalah meninjau hipotesis dan menyiapkan pasangan foto beserta izin. Belum ada eksperimen dengan foto pribadi.

## 20 Desember 2026 · Data sebelum inferensi
- Memeriksa 10 pasangan HEIC Samsung Galaxy A36 5G (3056 × 3056). NRP dan tanggal 20 Desember 2026 sesuai. Nama lokal diseragamkan berdasarkan nomor. JPEG lama tanpa EXIF tidak digunakan.
- Kelompok tekstur untuk mask 25% adalah 02 seprei, 03 keset, 10 tanaman. Kelompok struktur untuk 40% adalah 05 tangga, 08 jendela teralis, 09 pagar. Penetapan berdasarkan foto acuan sebelum melihat hasil rekonstruksi.

## 20 Desember 2026 · Eksperimen dan verifikasi
- Mencocokkan semua 20 blob HEIC di GitHub privat dengan salinan lokal. Seluruhnya identik. Bobot model tidak masuk Git.
- Menjalankan inferensi pada 10 foto × 3 mask × 3 metode. Empat radius tambahan di 25% menghasilkan 40 rekonstruksi tambahan. Tersedia 130 konfigurasi unik dengan lima waktu per konfigurasi setelah pemanasan. Data radius 3 masuk ke tabel utama dan ablation.
- Inferensi dijalankan melalui modul src.generate dan dilanjutkan dengan run_all.py --reports-only. Tersedia 30 grid dengan zoom, 90 baris utama dan 50 baris ablation. PSNR, SSIM dan LPIPS dihitung pada mask serta seluruh gambar. Pemeriksaan memakai Apple M4, CPU, 16 GB memori.
- Memperbaiki pemuatan kalibrasi LPIPS pada PyTorch dan menguji kembali. Sembilan pengujian lulus. Demo dengan file input dan mask bebas dari uji sintetis memakai radius 7.
- Membuat 10 soal visual acak tanpa nama metode dan EXIF. Google Forms belum diterbitkan dan respons belum dikumpulkan. Berikutnya kumpulkan minimal lima responden, rekap suara, lalu kerjakan interpretasi pribadi, tiga kasus gagal, presentasi, dan video.

## 21 Desember 2026 · Persiapan rekap
- Pemilik formulir melaporkan 11 respons. Jumlah tersebut belum menunjukkan kelengkapan jawaban tiap soal.
- Menyesuaikan pembaca CSV agar menerima judul dengan garis bawah seperti Q01_versi dan ZIP Google Forms. Menguji urutan kolom berubah, pemetaan A/B/C, kolom ganda, dan jawaban kosong. Sepuluh JPEG di folder unduhan cocok dengan materi survei lokal.

## 21 Desember 2026 · Hasil survei
- Memeriksa ekspor XLSX. Ada 11 respons lengkap dengan 11 inisial berbeda. Semua soal berisi 11 pilihan yang valid.
- Mencocokkan pemetaan per soal dengan urutan acak seed 1010 dan menghitung ulang secara terpisah. Hasilnya 74 suara LaMa, 35 MI-GAN dan 1 Telea. Arsip hanya berisi rekap tanpa identitas, cap waktu, atau masukan bebas.

## 21 Desember 2026 · Latihan demo
- Memasang kernel Python 3.11 dan memeriksa checksum kedua bobot. Notebook menggunakan fungsi pemrosesan input yang sama dengan demo.py.
- Menjalankan enam sel kode dari kernel baru. Contoh keramik dengan mask 25% selesai dalam 8,89 detik dan uji sintetis 640 × 360 dengan mask bebas selesai dalam 6,53 detik. Waktu ini mencakup pemuatan model, inferensi, visualisasi, dan pembacaan arsip pada masing-masing percobaan.
- Membandingkan radius 3 dengan 9 untuk keramik dan 3 dengan 7 untuk input eksternal. Tidak ada perubahan di luar mask. Uji jalur terminal dengan input eksternal juga berhasil. Seluruh 14 tes otomatis lulus.

## 21 Desember 2026 · Persiapan analisis mandiri
- Menjalankan Latihan_Analisis.ipynb dengan tiga contoh gambar dan zoom. Memeriksa 30 berkas grid dan mencocokkan 22 angka ringkasan dengan summary.csv serta radius.csv sampai enam desimal.
- Langkah berikutnya adalah menentukan tiga kasus berdasarkan pengamatan pribadi, menjelaskan dugaan penyebab serta cara menguji perbaikan, kemudian menilai H1–H5 berdasarkan kriteria awal. Catatan mahasiswa masih kosong.

## 21 Desember 2026 · Pengamatan pertama
- Mencatat pengamatan awal mahasiswa untuk foto 05 (tangga, mask 40%) di Latihan_Analisis.ipynb. Berikutnya, periksa satu detail pada posisi yang sama di acuan dan ketiga keluaran sebelum menetapkan pilihan akhir.

## 21 Desember 2026 · Pemeriksaan ulang dan bahan presentasi

- Menjalankan seluruh pipeline dengan `python run_all.py` di salinan kerja terpisah. Sebanyak 173 PNG, 30 grid JPEG dan kunci acak survei sama persis dengan keluaran awal. Skor di main.csv, ablation.csv, summary.csv dan radius.csv cocok. Waktu pemrosesan berbeda sehingga angka yang dilaporkan tetap memakai arsip 20 Desember.
- Memeriksa median lima pengukuran pada 130 konfigurasi, menghitung ulang 27 baris ringkasan utama dan 10 baris ringkasan radius. Semua 14 tes otomatis lulus. Enam sel demo berjalan dalam 5,98 detik saat dicoba dengan masukan sintetis 640 × 360 dan mask eksternal. Durasi ini termasuk proses memulai kernel.
- Menyusun 14 slide dengan template ITS 2027, PDF presentasi dan PDF isian. Memeriksa ulang hasil ekspor, grafik dan tabel. Menguji penyimpanan dan pembacaan kembali 19 kolom pada salinan terpisah. Menyiapkan panduan penjelasan fungsi square untuk latihan demo.
- Langkah berikutnya adalah melengkapi penilaian pribadi di slide 10–12, memastikan izin foto dan template, mengisi perubahan pribadi dalam deklarasi, merekam video dan memeriksa akses dosen. Daftar selengkapnya ada di [status tugas](STATUS_CPMK4.md).

## 21 Desember 2026 · Pemeriksaan tangga dan izin foto

- Chelsea mengonfirmasi hanya dirinya yang terlihat pada foto. Pernyataan sudah masuk README dan halaman 9 laporan. Dua isian pada halaman 6 memuat pengamatan awal dan dugaan Chelsea tentang ukuran mask. Ketiga isian itu masih bisa diedit.
- Menjalankan sel pembanding tangga 10%, 25% dan 40% dari arsip lokal. Hasil tersimpan di notebook untuk dibuka saat latihan. Selanjutnya pilih satu detail pada acuan dan periksa posisi yang sama pada ketiga ukuran sebelum menulis kesimpulan sendiri.

## 22 Desember 2026 · Latihan membaca H1–H5

- Menyimpan lima tanggapan awal mahasiswa di bagian B notebook latihan, terpisah dari keputusan akhir. Memeriksa kembali satuan dan kelompok foto pada tabel. Mulai dari SSIM pada foto tangga, jendela dan pagar dengan mask 40%.

## 22 Desember 2026 · Pemeriksaan tiga kasus dan bahan presentasi

- Mencatat pilihan Chelsea untuk perbandingan tangga pada mask 10%, perubahan warna dan motif wajah keset pada MI-GAN, serta garis keramik yang memudar pada Telea. Survei foto tangga tetap mengacu pada mask 40%.
- Menambahkan uji pembanding pada bagian C notebook. Untuk tangga dan keset, bagian tengah yang sama diukur pada tiga luas mask MI-GAN. Untuk keramik, Telea diuji pada radius 1, 3 dan 9 dengan mask 10%. Hasil radius 3 sama dengan keluaran awal. Piksel di luar mask tetap sama dalam sembilan pemeriksaan.
- Menjalankan notebook analisis dari kernel baru sampai selesai, termasuk memanggil ulang fungsi lihat setelah sel tambahan. Seluruh 14 tes otomatis juga lulus. Pengukuran tambahan disimpan terpisah dari tabel H1–H5.
- Memperbarui slide 10–14, mengekspor PDF dan menyimpan laporan isian terpisah dari template. Menyamakan tanggal latihan H1–H5 dengan commit 2940c63 dan mencocokkan sumber angka dengan arsip. Catatan awal tetap dibedakan dari keputusan pribadi.
- Berikutnya, periksa lagi keputusan H1–H5 dan tulis penyebab serta perbaikan tiap kasus dengan bahasa sendiri. Lengkapi slide terkait, rekam video dengan wajah dan suara, lalu periksa akses sebelum mengumpulkan.

## 22 Desember 2026 · Jawaban akhir dan penyajian hasil

- Memeriksa kembali angka dari CSV dan mencatat analisis Chelsea untuk tangga, keset, keramik serta H1–H5 di HIPOTESIS.md. H1, H2 dan H4 didukung pada data uji. H3 dan H5 tidak didukung.
- Menyamakan keputusan dan penjelasan pada slide serta catatan pembicara dengan laporan. Memeriksa tampilan 14 slide dan 14 halaman laporan. Template PDF awal tetap disimpan terpisah.
- Memisahkan galeri arsip dari hasil lokal. Menguji pilihan 10 foto dan tiga ukuran mask, tautan kasus dan tampilan pada lebar 320, 390 dan 1350 piksel. Seluruh 15 tes otomatis lulus pada Mac dengan data lengkap.
- Merapikan halaman utama GitHub, panduan teknis, deklarasi AI dan pengaturan VS Code khusus proyek. Rekaman dan pengumpulan belum dicatat sebagai kegiatan selesai.
