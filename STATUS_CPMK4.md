# CPMK 4 · Pemeriksaan sebelum pengumpulan

**Chelsea · 5054241010** · Batas pengumpulan di myITS Classroom **23 Desember 2026 pukul 23.59 WIB**.

## Berkas yang siap diperiksa

- [x] [Jawaban H1–H5 dan tiga kasus gagal](HIPOTESIS.md). Prediksi awal tetap tersimpan di commit `9a313f2`.
- [x] [PowerPoint](presentation/CPMK4_5054241010.pptx) dan [PDF presentasi](presentation/CPMK4_5054241010.pdf). Slide 10 memuat keputusan H1–H5. Slide 11–12 membahas tangga, keset dan keramik.
- [x] [Laporan PDF](laporan/Laporan_CPMK4_5054241010.pdf). Halaman 5–9 memuat analisis hipotesis. Halaman 10–13 memuat kasus gagal dan uji tambahan.
- [x] [Galeri HTML](laporan/index.html), [notebook demo](Demo_CPMK4.ipynb), [logbook](LOGBOOK.md) dan [deklarasi AI](AI_DECLARATION.md).

## Sebelum mengirim

- [ ] Konfirmasi apakah template ITS 2027 yang dipakai diterima untuk tugas yang menyebut `IF_PPT_Template_1`. Pastikan nama Chelsea sesuai daftar kelas.
- [ ] [Latihan demo](PANDUAN_DEMO.md) lalu rekam layar, wajah dan suara selama maksimal 8 menit. Jelaskan satu fungsi inti baris demi baris. Catat kegiatan setelah dilakukan.
- [ ] Pastikan dosen dapat mengakses video dan repo privat dari akunnya. Jaga kerahasiaan foto asli dan EXIF.
- [ ] Kirim tautan GitHub, tautan video, PPTX dan PDF presentasi ke myITS Classroom. Simpan bukti pengumpulan.

## Yang sudah diperiksa

| Bagian | Bukti per 22 Desember |
|---|---|
| Penugasan | NRP berakhir 010. Track I, Telea, LaMa dan MI-GAN. Mask tengah dengan luas 10%, 25% dan 40%. |
| Data | 10 pasang HEIC dengan EXIF, masing-masing satu foto acuan dan satu foto berkertas NRP serta tanggal. Pemeriksaan berkas asli dan dua bobot model lulus. Chelsea mengonfirmasi hanya dirinya yang terlihat. [Pernyataan izin](README.md#data-dan-izin) sudah ada. |
| Kondisi sulit | Tekstur pada 02, 03, 10 dan struktur pada 05, 08, 09. |
| Urutan kerja | Hipotesis tersimpan pada 20 Desember pukul 11.04 WIB di commit 9a313f2, sebelum eksperimen foto pribadi. |
| Hasil | [90 pengukuran utama](laporan/2026-12-20/main.csv), [50 pengukuran radius](laporan/2026-12-20/ablation.csv) dan [grafik](laporan/2026-12-20/ablation.png). Sepuluh hasil radius 3 dipakai di kedua tabel, sehingga ada 130 konfigurasi unik. |
| Survei | [11 respons lengkap dan 110 suara](laporan/2026-12-21/). LaMa 74, MI-GAN 35, Telea 1. Foto 05 saja mendapat 10 suara MI-GAN dan 1 LaMa. Urutan A/B/C diacak per soal. Rekap mengasumsikan urutan gambar di formulir sesuai berkas Q01–Q10. |
| Uji ulang | 15 tes otomatis lulus. Satu proses penuh di folder terpisah menghasilkan 173 PNG, 30 grid dan kunci survei yang identik. Semua skor sama. Waktu proses berubah antarpercobaan sehingga laporan tetap memakai waktu dari 20 Desember. |
| Demo | Enam sel berjalan dari kernel baru dengan input sintetis 640 × 360 dan mask bebas. Ini uji kesiapan teknis. Input yang akan dipilih dosen belum diketahui. |
| Berkas | 14 slide dengan catatan pembicara, PDF presentasi 14 halaman dan laporan 14 halaman dengan penanda halaman. Template isian awal disimpan terpisah. |

**Cakupan reproduksi.** Perintah `python run_all.py` membuat gambar, tabel eksperimen dan bahan survei. Rekap respons berasal dari ekspor Google Forms melalui [prosedur terpisah](SURVEI.md). Presentasi, laporan dan video disiapkan terpisah. Bobot model tidak masuk Git.

## Latihan membaca foto tangga

Lihat baris bawah dari kiri ke kanan. Cocokkan posisi anak tangga dan isi ruang di antara dua anak tangga dengan acuan. Sebutkan terpisah apa yang kembali dan apa yang berbeda. Hanya mask 40% yang dinilai dalam survei foto ini.

![Masukan dan hasil MI-GAN untuk tiga luas mask](laporan/2026-12-21/tangga-migan.png)
