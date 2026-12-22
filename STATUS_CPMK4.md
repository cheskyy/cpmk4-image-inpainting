# CPMK 4 · Cek sebelum mengumpulkan

**Chelsea · 5054241010 · 22 Desember 2026**
Batas pengumpulan di myITS Classroom **23 Desember 2026 pukul 23.59 WIB**. Siapkan tautan repositori, tautan video demo, presentasi PPTX dan PDF. Laporan isian merupakan bahan tambahan untuk menyusun jawaban pribadi.

## Mulai dari sini

1. Buka [laporan dengan catatan terbaru](laporan/Laporan_CPMK4_5054241010.pdf) di Preview atau Acrobat. Gunakan [penjelasan dan gambar uji](laporan/2026-12-22/) untuk belajar. Laporan berisi 13 isian awal dari 19 kolom. Enam kolom masih kosong, yaitu tiga penyebab, dua usulan perbaikan dan tautan video. Lima tanggapan awal H1–H5 masih membutuhkan keputusan beserta alasan.
2. Buka [slide yang bisa diedit](presentation/CPMK4_5054241010.pptx). Setelah melengkapi slide 10–12, ekspor ulang ke [PDF presentasi](presentation/CPMK4_5054241010.pdf) dan periksa 14 halamannya. Perubahan di laporan tidak otomatis masuk ke slide.
3. Latihan di [notebook demo](Demo_CPMK4.ipynb) dengan kernel **CPMK4 Inpainting (Python 3.11)**. Gunakan [panduan video](PANDUAN_DEMO.md) untuk latihan menjelaskan fungsi dan merekam layar.

## Yang masih membutuhkan jawaban pribadi

- [ ] **Halaman 5 dan slide 10.** Tinjau ulang lima tanggapan awal. Lengkapi tiap keputusan dengan angka dan alasan. H3 memakai selisih SSIM, H4 memakai waktu dalam detik, dan H5 memakai tiga foto tekstur. Jangan mengubah [prediksi awal](HIPOTESIS.md).
- [ ] **Halaman 6 dan slide 11.** Tulis dugaan penyebab dari cara kerja MI-GAN dan sebutkan bagian tangga yang dipakai untuk menilai usulan mask 10%.
- [ ] **Halaman 7–8 dan slide 12.** Pengamatan pribadi pada keset dan keramik sudah masuk. Lengkapi alasan dan perbaikan dengan melihat [perbandingan tiga percobaan](laporan/2026-12-22/perbandingan.png). Tentukan juga ciri keberhasilan yang ingin diperiksa.
- [x] **Catatan kegiatan dan bantuan AI.** [Logbook](LOGBOOK.md) dan [deklarasi](AI_DECLARATION.md) sudah mencakup pekerjaan sampai 22 Desember. Tambahkan kegiatan berikutnya setelah dilakukan.
- [ ] **Template dan nama.** Bahan ini memakai ITS_Template_Presentasi_2027 yang diberikan Chelsea. Panduan menyebut IF_PPT_Template_1. Konfirmasikan apakah template ITS ini diterima. Cek juga apakah nama Chelsea di sampul sesuai daftar kelas. Font slide adalah Work Sans.
- [ ] **Video dan akses.** Rekam wajah, suara dan layar maksimal 8 menit. Pastikan dosen bisa membuka tautan video dan repo privat lewat akun yang tepat. Jangan publikasikan foto asli dan data EXIF. Perbarui logbook sesudah latihan dan pengumpulan.
- [ ] Kirim tautan dan kedua berkas presentasi setelah mengecek versi akhir. Belum ada pengumpulan otomatis ke myITS.

Panduan tugas mengharuskan mahasiswa menulis sendiri analisis tiga kasus gagal dan perbandingan hipotesis. Gambar, perhitungan dan pertanyaan panduan tersedia untuk membantu pemeriksaan. Pilihan responden tidak menjelaskan alasan mereka memilih karena pertanyaan hanya meminta versi yang paling realistis.

## Yang sudah diperiksa

| Bagian | Bukti per 22 Desember |
|---|---|
| Penugasan | NRP berakhir 010. Track I, Telea, LaMa dan MI-GAN. Mask tengah dengan luas 10%, 25% dan 40%. |
| Data | 10 pasang HEIC dengan EXIF, masing-masing satu foto acuan dan satu foto berkertas NRP serta tanggal. Pemeriksaan berkas asli dan dua bobot model lulus. Chelsea mengonfirmasi hanya dirinya yang terlihat. [Pernyataan izin](README.md#data-dan-izin) sudah ada. |
| Kondisi sulit | Tekstur pada 02, 03, 10 dan struktur pada 05, 08, 09. |
| Urutan kerja | Hipotesis tersimpan pada 20 Desember pukul 11.04 WIB di commit 9a313f2, sebelum eksperimen foto pribadi. |
| Hasil | [90 pengukuran utama](laporan/2026-12-20/main.csv), [50 pengukuran radius](laporan/2026-12-20/ablation.csv) dan [grafik](laporan/2026-12-20/ablation.png). Sepuluh hasil radius 3 dipakai di kedua tabel, sehingga ada 130 konfigurasi unik. |
| Survei | [11 respons lengkap dan 110 suara](laporan/2026-12-21/). LaMa 74, MI-GAN 35, Telea 1. Foto 05 saja mendapat 10 suara MI-GAN dan 1 LaMa. Urutan A/B/C diacak per soal. Rekap mengasumsikan urutan gambar di formulir sesuai berkas Q01–Q10. |
| Uji ulang | 14 tes otomatis lulus. Satu proses penuh di folder terpisah menghasilkan 173 PNG, 30 grid dan kunci survei yang identik. Semua skor sama. Waktu proses berubah antarpercobaan sehingga laporan tetap memakai waktu dari 20 Desember. |
| Demo | Enam sel berjalan dari kernel baru dengan input sintetis 640 × 360 dan mask bebas. Ini uji kesiapan teknis. Input yang akan dipilih dosen belum diketahui. |
| Berkas | 14 slide dengan catatan pembicara, PDF 14 halaman, dan laporan isian 9 halaman. Seluruh 19 kolom bisa diisi dan dibuka kembali pada salinan uji. |

**Cakupan reproduksi.** Perintah `python run_all.py` membuat gambar, tabel eksperimen dan bahan survei. Rekap respons berasal dari ekspor Google Forms melalui [prosedur terpisah](SURVEI.md). Presentasi, laporan dan video disiapkan terpisah. Bobot model tidak masuk Git.

## Latihan membaca foto tangga

Lihat baris bawah dari kiri ke kanan. Cocokkan posisi anak tangga dan isi ruang di antara dua anak tangga dengan acuan. Sebutkan terpisah apa yang kembali dan apa yang berbeda. Hanya mask 40% yang dinilai dalam survei foto ini.

![Masukan dan hasil MI-GAN untuk tiga luas mask](laporan/2026-12-21/tangga-migan.png)
