# Deklarasi penggunaan AI · Draf
Alat yang digunakan adalah OpenAI Codex. Versi aplikasi desktop 26.1215.41732.

## Tujuan dan cakupan
AI membantu membaca aturan NRP, meninjau materi, memilih model, menyiapkan lingkungan, membuat benchmark sintetis, dan menyusun draf hipotesis. Kontribusi mencakup seluruh benchmark.py, Benchmark.command, setup.sh, requirements.txt, checksums.txt, .gitignore, serta draf awal README, LOGBOOK, HIPOTESIS dan deklarasi ini.

## Prompt utama
> oke kita pakai MI-GAN, tolong setup environment dan coba benchmark Telea, LaMa, dan MI-GAN di mac ku dulu untuk memastikan semuanya bisa jalan lancar saat live demo

> oke lanjut, tolong setup repository Git untuk tugas CPMK4 ini, susun struktur foldernya dan bantu aku buat HIPOTESIS.md sebelum kita mulai eksperimen dengan foto asli

## Saran awal yang kurang tepat
AI awalnya mengusulkan MAT sebelum mengecek perangkat. Pemeriksaan spesifikasi menunjukkan MacBook Air M4. [Petunjuk instalasi MAT](https://github.com/fenglinglwb/MAT) mencantumkan CUDA 11.0 sehingga konfigurasi rujukan tidak langsung sesuai. Pengguna memilih MI-GAN dan AI menguji versi ONNX di CPU dengan pola sintetis.

## Sebelum pengumpulan
Lengkapi perubahan yang dilakukan sendiri beserta alasan dan cara verifikasi, serta penggunaan AI berikutnya. Analisis kasus gagal dan perbandingan hipotesis dengan hasil harus ditulis sendiri oleh mahasiswa.

## Implementasi dan pengujian
> oke lanjut, tolong masukin 20 foto terbaru tadi ke repo github ku, terus mulai implementasi pipeline eksperimennya sesuai ketentuan tugas CPMK41

AI membantu menyalin file asli tanpa mengubah isinya, mengecek metadata, menyiapkan kode eksperimen dan pengujian, serta menyusun materi pilihan A/B/C. Cakupan kode adalah seluruh run_all.py, demo.py, count_votes.py, src/*.py, tests/*.py dan pembaruan setup.sh. AI juga menyiapkan README, SURVEI, dan pembaruan log proses. Data foto berasal dari kamera pengguna. Tanggapan responden harus dikumpulkan dari manusia.

Masalah yang terdeteksi saat pengujian adalah pemuatan bobot kalibrasi LPIPS lama oleh PyTorch. Inisialisasi awal gagal dengan UnpicklingError. Kode revisi memeriksa hash berkas kalibrasi tetap dari paket lpips 0.1.4 dan memvalidasi tujuh lapisan. Verifikasi meliputi pemeriksaan bahwa citra identik menghasilkan LPIPS nol serta pemeriksaan dengan citra berbeda.

## Rekap dan persiapan demo
> eh, aku uda ada 11 respons bisa lanjut ke tahap selanjutnya? aku mau setiap ada update an kamu langsung masukan di github dan sini, tambahkan .ipynb untuk mempermudah demo beso

AI membantu menyesuaikan pembaca CSV/ZIP dan menguji pemetaan huruf sesuai nomor soal. Pengujian memakai contoh terpisah dari survei asli. AI tidak mengisi formulir.

AI membantu menambah dukungan XLSX di count_votes.py, memeriksa respons dari ekspor pemilik, menghitung suara per metode dan memeriksa rekap terhadap kunci acak. Rekap di laporan/2026-12-21 berisi statistik deskriptif.

AI juga membantu membuat Demo_CPMK4.ipynb, src/demo_view.py, requirements-demo.txt, tests/test_demo.py, revisi fungsi input pada demo.py dan pembaruan dokumentasi serta setup.sh. Verifikasi dilakukan dengan menjalankan notebook dari kernel baru untuk foto keramik dan pasangan foto-mask eksternal, lalu memeriksa hasil dan piksel di luar mask.

## Lembar kerja analisis
> lanjut ke analisis tiga kasusu gagal dan perbandingan hipotesis dengan hasil

AI membantu membuat kode dan pertanyaan latihan di Latihan_Analisis.ipynb, menampilkan tiga contoh grid yang sudah ada, serta memeriksa perhitungan metrik dari arsip. AI juga memperbarui petunjuk di README dan logbook. Sel catatan pribadi disediakan kosong untuk pengamatan, penjelasan teori, usulan perbaikan dan keputusan mahasiswa atas hipotesis.

Untuk pengamatan pertama, AI menyalin empat jawaban mahasiswa dari percakapan ke sel catatan tanpa mengubah kata-katanya.

## 21 Desember 2026 · Presentasi dan laporan

> jangan lupa untuk template laporan pdf, dan jangan lupa refresh vs code ku update maksudnya isinya, dan commit github, gunakan bahasa yang mudah aku pahami, keseluruhan

OpenAI Codex membantu menata slide 1–14 dan catatan pembicara memakai template ITS dari mahasiswa, mengekspor PDF presentasi, menyusun halaman 1–9 template laporan dan menyiapkan seluruh STATUS_CPMK4.md serta PANDUAN_DEMO.md. AI juga memperbarui README, LOGBOOK dan deklarasi ini. Angka berasal dari arsip eksperimen dan rekap suara. Foto berasal dari mahasiswa. Catatan pengamatan pertama pada slide 11 dan halaman 6 merangkum jawaban mahasiswa tentang tangga. Keputusan H1–H5 dan analisis penyebab serta perbaikan tiga kasus masih harus ditulis sendiri oleh mahasiswa.

**Contoh kesalahan dan cara memeriksa.** Format awal pembaca respons belum mendukung judul seperti Q01_versi. Saat judul di formulir dibandingkan dengan pola pencarian, garis bawah terbaca sebagai bagian kata. Pola di count_votes.py disesuaikan dan diuji dengan contoh soal berurutan terbalik, nomor ganda dan jawaban kosong. Rekap ekspor asli menghasilkan 11 pilihan valid untuk masing-masing dari 10 soal.

**Bagian yang dikerjakan mahasiswa.** Mahasiswa memotret data pribadi, memilih MI-GAN, menyusun formulir Google Forms secara manual dan menyampaikan pengamatan foto tangga. Sebelum pengumpulan, tambahkan bagian yang benar-benar kamu perbaiki atau tulis ulang sendiri, alasan perubahan dan cara memeriksa hasilnya.

**Pembaruan setelah konfirmasi.** Mahasiswa mengonfirmasi bahwa hanya dirinya yang terlihat pada foto. AI memasukkan pernyataan tersebut ke README dan halaman 9, merangkum dua catatan mahasiswa pada halaman 6, serta menambahkan pertanyaan panduan. Sel tambahan di Latihan_Analisis.ipynb menampilkan foto 05 pada tiga ukuran mask untuk memeriksa dugaan mahasiswa. Dugaan itu belum menjadi kesimpulan.

**Latihan H1–H5.** AI menyalin lima tanggapan awal mahasiswa ke bagian B Latihan_Analisis.ipynb dan menambahkan petunjuk untuk membaca tabel. Jawaban setelah memeriksa data tetap disediakan untuk diisi mahasiswa.
