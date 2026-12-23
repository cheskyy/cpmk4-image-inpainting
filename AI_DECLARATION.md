# Deklarasi penggunaan AI

**Chelsea · 5054241010 · Visi Komputer · CPMK 4 · 23 Desember 2026**

Saya menggunakan OpenAI Codex melalui aplikasi desktop versi 26.1215.41732. Saya memakainya untuk memahami materi, menyiapkan eksperimen di Mac, menulis dan menguji kode, mengolah jawaban survei, serta menyusun bahan demo dan presentasi.

## Bagian yang saya kerjakan dan keputusan yang saya ambil

- Saya memilih MI-GAN sebagai metode ketiga setelah mempertimbangkan perangkat yang saya pakai untuk demo. Saya menggunakan MacBook Air M4 dengan RAM 16 GB dan menjalankan model di CPU.
- Saya memotret ulang objek di sekitar saya. Dengan begitu, setiap foto memiliki foto pendamping di lokasi yang sama dengan kertas NRP dan tanggal. Hanya saya yang terlihat pada foto.
- Saya membuat Google Forms secara manual menggunakan gambar perbandingan A/B/C. Saya tidak menampilkan nama metode atau foto asli agar teman-teman memilih berdasarkan tampilan hasilnya. Mereka mengisi sendiri formulir tersebut.
- Saya mengamati hasil pada foto tangga, keset dan keramik, lalu menyampaikan dugaan penyebab serta usulan perbaikannya. Saya juga menyampaikan keputusan dan alasan untuk H1–H5. Kriteria awal dan keputusan akhir tercatat di HIPOTESIS.md.

## Bagian yang dibantu AI

| Berkas atau bagian | Bantuan yang diberikan |
|---|---|
| `benchmark.py`, `Benchmark.command`, `setup.sh`, kedua berkas requirements, `checksums.txt`, `data.sha256` dan konfigurasi Git | Menyiapkan lingkungan Python, mengunduh dan memeriksa bobot, menguji kecepatan pada gambar sintetis dan memeriksa keutuhan berkas. |
| [HIPOTESIS.md](HIPOTESIS.md) | Membantu menyusun draf lima prediksi, alasan dan kriteria sebelum eksperimen foto pribadi. Dokumen awal tersimpan di commit 9a313f2. Setelah eksperimen, AI membantu mencocokkan jawaban saya dengan CSV, memeriksa pembulatan, memperbaiki ejaan dan menyusun tabel. |
| `run_all.py`, `demo.py`, seluruh `src/*.py` dan `tests/*.py` | Menulis kode untuk membuat mask, menjalankan metode, menghitung metrik, mencatat waktu, menyusun gambar perbandingan dan menguji hasil. |
| [count_votes.py](count_votes.py), [SURVEI.md](SURVEI.md) dan [rekap](laporan/2026-12-21/) | Menyiapkan gambar acak, membaca ekspor formulir dan mencocokkan pilihan A/B/C dengan kunci tiap soal. AI tidak mengisi survei. |
| [Demo_CPMK4.ipynb](Demo_CPMK4.ipynb) dan [Latihan_Analisis.ipynb](Latihan_Analisis.ipynb) | Menyusun sel kode, pertanyaan latihan dan visualisasi. Menyalin jawaban awal saya serta memberi petunjuk mengenai arah metrik dan satuannya. |
| Presentasi slide 1–14 dan laporan halaman 1–14 | Menata template ITS, menyiapkan catatan pembicara, grafik, tabel dan formulir awal. Merapikan dan meringkas jawaban saya dari HIPOTESIS.md ke slide serta menyertakan pembahasan lengkap di laporan. |
| Dokumentasi, pengaturan VS Code dan galeri HTML | Menyusun dokumentasi dari percakapan, hasil uji, catatan waktu dan riwayat Git. Membuat tampilan interaktif dan menguji navigasi galeri. |

## Contoh kesalahan AI dan cara memeriksanya

Pembaca survei versi awal tidak mengenali judul seperti `Q01_versi mana yang paling realistis?`. Kode menganggap garis bawah sebagai bagian dari kata sehingga nomor pertanyaan tidak terbaca seperti yang diharapkan.

Judul yang tampil di Google Forms dibandingkan dengan pola pencarian di program. Dengan bantuan AI, pola di [count_votes.py, baris 56–63](count_votes.py#L56-L63) diubah agar menerima garis bawah setelah nomor soal. Program tetap menolak nomor ganda dan jawaban kosong.

[Pengujian survei](tests/test_survey.py) memakai urutan kolom terbalik dan contoh jawaban yang sengaja dibuat tidak lengkap. Pada ekspor asli, masing-masing dari 10 soal memiliki 11 jawaban sah. Totalnya 110 pilihan. Hanya rekap tanpa data pribadi responden yang disimpan di Git.

## Prompt utama

> oke kita pakai MI-GAN, tolong setup environment dan coba benchmark Telea, LaMa, dan MI-GAN di mac ku dulu untuk memastikan semuanya bisa jalan lancar saat live demo

> oke lanjut, tolong setup repository Git untuk tugas CPMK4 ini, susun struktur foldernya dan bantu aku buat HIPOTESIS.md sebelum kita mulai eksperimen dengan foto asli

> oke lanjut, tolong masukin 20 foto terbaru tadi ke repo github ku, terus mulai implementasi pipeline eksperimennya sesuai ketentuan tugas CPMK41

> eh, aku uda ada 11 respons bisa lanjut ke tahap selanjutnya? aku mau setiap ada update an kamu langsung masukan di github dan sini, tambahkan .ipynb untuk mempermudah demo beso

> oke lanjut, bantu aku analisis tiga kasus gagal dulu ya, mulai dari tangga, jelasin pelan pelan terus tanyain aku satu satu

> jangan lupa untuk template laporan pdf, dan jangan lupa refresh vs code ku update maksudnya isinya, dan commit github, gunakan bahasa yang mudah aku pahami, keseluruhan

## Pemeriksaan tambahan pada 22 Desember

Atas permintaan saya untuk merapikan jawaban, Codex memperbaiki ejaan dan memendekkan catatan awal di notebook serta laporan isian. Versi awal tetap ada di notebook. Codex menambahkan kode bagian C, membuat [gambar dan petunjuk belajar](laporan/2026-12-22/), memeriksa area penilaian yang sama dan menata pengamatan saya pada slide 11–12. Uji pembanding ini dilakukan setelah melihat hasil awal. Data awal dan kriteria H1–H5 tidak diubah.

## Penyelarasan hasil akhir

> oke lanjut, tolong sinkronkan semua jawabanku di HIPOTESIS.md ke PPT dan laporan PDF, finalisasikan semuanya dengan teliti, jangan lupa update di VS Code dan commit github ya

> dan untuk .html nya juga rapihkan agar mudah di pahami dan dibaca

Keputusan H1 mempertimbangkan kolom ukuran mask pada CSV. Untuk H3, selisih dihitung sebelum pembulatan. H5 memakai tiga foto tekstur. Galeri menampilkan hasil eksperimen yang sama dengan dokumen akhir dan tidak memuat identitas responden.

## Pembaruan 23 Desember

Saya menggunakan Codex untuk menyatukan demo dalam satu notebook, menampilkan metrik, menyiapkan uji foto lokal dan merapikan dokumentasi. Rekaman Zoom berasal dari presentasi saya. Codex membantu menyunting dua rekaman Zoom saya dan memperbarui tautan pengumpulan. Versi akhir menggunakan suara serta kecepatan asli kedua rekaman.
