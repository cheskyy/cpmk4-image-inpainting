# Hipotesis eksperimen inpainting
**NRP 5054241010 · Track I · 20 Desember 2026**

Dokumen ini disusun setelah uji fungsi dan waktu pada pola sintetis, sebelum eksperimen foto pribadi. Prediksi kecepatan mempertimbangkan uji awal tersebut. Prediksi kualitas akan diuji pada foto pribadi.

## Pertanyaan penelitian
Ketika luas bagian yang hilang meningkat dari 10% menjadi 40%, metode mana yang paling baik memulihkan struktur dan tekstur, dan berapa lama waktu yang dibutuhkan?

## Prediksi dan kriteria pengujian

| Kode | Prediksi | Alasan | Kriteria dukungan |
|---|---|---|---|
| H1 | LaMa paling baik menjaga struktur pada mask 40% yang memotong garis, pagar, atau tepi bangunan. | Konvolusi Fourier memungkinkan LaMa memanfaatkan konteks dari bagian gambar yang berjauhan untuk menyambungkan struktur. | Pada kelompok struktur, rata-rata SSIM di area mask 40% untuk LaMa lebih tinggi daripada masing-masing metode lain. |
| H2 | MI-GAN menghasilkan tekstur yang lebih mirip acuan secara perseptual daripada Telea pada mask 25%. | Generator yang dilatih secara adversarial dapat membentuk detail tekstur. Telea menyebarkan informasi lokal dari tepi sehingga pola rumit lebih sulit dipertahankan. | Pada kelompok tekstur, rata-rata LPIPS di area mask 25% untuk MI-GAN lebih rendah daripada Telea. |
| H3 | Kualitas Telea lebih sensitif terhadap pembesaran mask dibandingkan kedua model lain. | Semakin jauh pusat lubang dari tepi, semakin banyak piksel yang diperkirakan dari hasil pengisian sebelumnya. | Hitung SSIM mask 10% dikurangi SSIM mask 40% per foto. Rata-rata penurunan Telea positif dan lebih besar daripada masing-masing model lain. |
| H4 | Telea paling cepat, disusul MI-GAN lalu LaMa pada CPU M4. | Telea tidak menjalankan jaringan saraf. MI-GAN dirancang untuk perangkat dengan sumber daya terbatas. Urutan ini juga terlihat pada uji teknis awal. | Median waktu per metode mengikuti urutan tersebut pada setiap ukuran mask setelah pemanasan. |
| H5 | Pada tekstur, radius Telea 9 piksel menghaluskan terlalu banyak detail dibandingkan radius 3 piksel. | Lingkungan yang lebih lebar dapat mencampur warna dari bagian pola yang berbeda. | Pada kelompok tekstur dengan mask 25%, rata-rata SSIM mask radius 9 lebih rendah daripada radius 3. |

## Rancangan sebelum melihat hasil
1. Gunakan minimal 10 foto sendiri. Tandai kelompok tekstur dan struktur dari foto acuan serta posisi mask sebelum menjalankan model. Siapkan minimal dua foto yang menutupi tekstur pada mask 25% dan minimal satu kasus struktur pada 40%. Satu foto boleh masuk kedua kelompok. Laporkan jumlah foto tiap kelompok dan tampilkan nilai per foto, terutama jika hanya ada satu kasus.
2. Pertahankan file asli beserta EXIF. Untuk salinan kerja, sesuaikan orientasi, potong persegi di tengah, lalu ubah ke 512 × 512. Gunakan salinan utuh ini sebagai acuan. Letakkan mask persegi di tengah dengan sisi 162, 256, dan 324 piksel. Catat rasio aktual karena pembulatan.
3. Berikan foto rusak dan lokasi mask identik kepada ketiga metode. Balik konvensi mask untuk MI-GAN. Pastikan piksel asli di dalam mask tidak masuk ke model. Gunakan Telea radius 3 piksel sebagai standar. Catat perubahan pipeline sebelum eksperimen jika diperlukan.
4. Hitung PSNR, SSIM, dan LPIPS untuk seluruh citra serta wilayah mask. Gunakan galat piksel dalam mask untuk PSNR lokal. Untuk SSIM dan LPIPS lokal, rata-ratakan peta spasial pada lokasi mask setelah menyamakan resolusi peta. Catat konfigurasi metrik dan perlakuan batas. Beri bobot sama untuk setiap foto. Nilai seri tidak mendukung klaim keunggulan.
5. Ukur waktu pemrosesan per foto dengan CPU, empat thread ONNX, satu pemanasan dan lima pengulangan. Gunakan median lima waktu per foto, lalu median antarfoto untuk H4. Pisahkan pemuatan model, pembacaan berkas, penyimpanan, dan evaluasi metrik dari waktu pemrosesan.
6. Untuk ablation, variasikan hanya radius Telea pada 1, 3, 5, 7, dan 9 piksel dengan mask 25% yang sama. Tampilkan grafik metrik untuk semua radius. Gunakan kelompok tekstur untuk menguji H5.
7. Siapkan grid dan zoom batas mask. Acak urutan tiga hasil tanpa label metode untuk minimal lima responden. Gunakan seed 1010 untuk pengacakan dan catat jumlah suara paling realistis per metode.

## Rekam perubahan
Pertahankan commit awal. Jika ada perubahan rancangan, catat tanggal, alasan, dan apakah hasil foto pribadi sudah dilihat di LOGBOOK.md. Mahasiswa menulis sendiri perbandingan hipotesis dengan hasil setelah eksperimen.

## Catatan setelah eksperimen · 22 Desember 2026

### Kasus 1 · Tangga, MI-GAN, mask 40%

Menurutku, saat mask menutupi 40% foto, banyak informasi penting ikut hilang, terutama bentuk dan posisi anak tangga. Petunjuk yang tersisa terlalu sedikit untuk mengenali susunan tangga secara utuh. Akibatnya, MI-GAN kesulitan memperkirakan bentuk tangga di bagian yang tertutup.

### Kasus 2 · Keset, MI-GAN, mask 25%

Menurutku, meskipun mask hanya menutupi 25% foto, bagian yang tertutup justru memuat detail khas dari motif wajah, seperti bentuk mata, mulut, dan garis wajah. Akibatnya, MI-GAN kesulitan menebak detail yang hilang. Warna dan polanya sekilas terlihat mirip, tetapi bentuk wajahnya berbeda dari motif asli.

Dari foto ini, aku menduga keberhasilan rekonstruksi juga dipengaruhi oleh kerumitan objek dan detail apa saja yang tertutup, selain luas mask.

**Hasil saat mask diperkecil**

Saat mask diperkecil dari 40% ke 25% lalu 10%, SSIM naik dari 0,2119 ke 0,2243 lalu 0,2411. Ketiga nilai ini diukur pada [area tengah yang sama, 162 × 162 piksel](laporan/2026-12-22/). Menurutku, meskipun skornya naik, bentuk wajah pada keset masih belum sesuai dengan motif asli.

**Usulan perbaikan dan cara mengeceknya**

Aku ingin mencoba rekonstruksi bertahap. Pertama, model memperkirakan bentuk mata, mulut, dan garis wajah lewat garis tepi atau sketsa. Setelah itu, model mengisi warna dan teksturnya. Aku juga ingin mencoba memotong gambar di sekitar motif wajah dan menyesuaikan model dengan gaya gambar pada keset. Pendekatan ini belum diuji dalam eksperimen ini.

Untuk mengecek hasilnya, aku akan membandingkan hasil awal dan hasil perbaikan pada foto dan mask yang sama. Selain SSIM untuk kemiripan struktur, aku akan melihat LPIPS untuk kemiripan visual. Aku juga akan mencocokkan bentuk dan posisi mata, mulut, serta garis wajah dengan foto asli.

### Kasus 3 · Keramik, Telea, mask 10%

Menurutku, Telea kesulitan menyambungkan garis antarkeramik karena garisnya tipis. Di tepi mask, hanya sedikit piksel yang mewakili garis itu, sedangkan warna keramik di sekitarnya jauh lebih dominan. Saat mengisi bagian yang hilang, Telea menggunakan rata-rata berbobot dari piksel di sekitarnya. Aku menduga warna garis ikut tercampur dengan warna keramik sehingga garisnya makin samar dan akhirnya tidak terlihat di bagian tengah.

**Usulan perbaikan**

Menurutku, mengubah radius Telea saja belum cukup. Bagian garis yang tertutup mask sudah hilang, jadi memperbesar radius tidak langsung memberi tahu Telea bagaimana garis itu harus tersambung. Aku ingin menyambungkan dulu kedua ujung garis yang masih terlihat di tepi mask, lalu mengisi warna keramik di sekitarnya. Cara ini belum diuji.

## Perbandingan hipotesis dengan hasil eksperimen

### H1 · Kemiripan struktur pada mask 40%

**Keputusanku.** Hasilnya mendukung H1 untuk tiga foto yang aku uji. Rata-rata SSIM LaMa di area mask lebih tinggi daripada Telea dan MI-GAN. Karena baru ada tiga foto, menurutku hasil ini belum cukup untuk menyimpulkan bahwa LaMa selalu lebih baik pada objek lain.

**Bukti pengukuran.** Ketiga foto memakai mask persegi 324 × 324 piksel pada gambar 512 × 512 piksel. Targetnya 40% dari luas foto. Setelah panjang sisi dibulatkan, luas sebenarnya menjadi 40,045%. Ukuran dan skor tiap foto tercatat di [data eksperimen](laporan/2026-12-20/main.csv) pada kolom `percent`, `actual_percent` dan `ssim_mask`.

| Foto | Mask target | Telea | LaMa | MI-GAN | Selisih LaMa − Telea |
|---|---:|---:|---:|---:|---:|
| 05 · Tangga | 40% | 0,4388 | 0,4433 | 0,3857 | 0,0046 |
| 08 · Jendela teralis | 40% | 0,4928 | 0,5076 | 0,2367 | 0,0148 |
| 09 · Pagar | 40% | 0,4075 | 0,7145 | 0,3858 | 0,3070 |
| **Rata-rata** | **40%** | **0,4463** | **0,5551** | **0,3361** | **0,1088** |

Semua selisih dihitung dari skor asli sebelum dibulatkan. LaMa unggul dari MI-GAN di ketiga foto. Dibandingkan dengan Telea, selisihnya kecil pada tangga dan jendela, tetapi jauh lebih besar pada pagar. Median selisih per foto hanya 0,0148. Angka ini membantuku melihat seberapa besar pengaruh foto pagar terhadap rata-rata selisih sebesar 0,1088.

**Dugaanku tentang cara kerja LaMa.** LaMa memakai *Fast Fourier Convolution* (FFC). Cabang lokal mengolah detail di sekitar piksel, sedangkan cabang Fourier memanfaatkan informasi dari bagian gambar yang berjauhan. Pada foto pagar, pola yang masih terlihat di kiri dan kanan mask bisa menjadi petunjuk untuk menyambungkan garis di tengah. Ini dugaan tentang cara kerja model. Eksperimen ini belum menguji pengaruh FFC secara terpisah.

**Kalau pengujiannya dilanjutkan.** Aku ingin menguji lebih dari sepuluh foto struktur dengan mask 40%, termasuk objek yang polanya tidak berulang. Aku akan tetap mencatat luas mask, skor tiap foto, rata-rata dan median selisih. Jika jumlah pasangan foto sudah memadai, aku juga ingin mempertimbangkan uji Wilcoxon signed-rank pada selisih skor berpasangan. Untuk melengkapi SSIM, aku bisa memeriksa LPIPS yang sudah diukur dan membandingkan langsung bentuk garis pada hasil dengan foto asli.

### H2 · Kemiripan tekstur pada mask 25%

**Keputusanku.** Hasilnya mendukung H2 untuk tiga foto bertekstur yang aku uji. Pada mask 25% yang sama, LPIPS MI-GAN lebih rendah daripada Telea di ketiga foto. Rata-ratanya 0,4242 untuk MI-GAN dan 0,6147 untuk Telea. Semakin kecil LPIPS, semakin mirip fitur visual hasil rekonstruksi dengan foto asli menurut metrik ini.

| Foto | Mask | MI-GAN | Telea | Selisih Telea − MI-GAN |
|---|---:|---:|---:|---:|
| 02 · Seprei | 25% | 0,3238 | 0,4377 | 0,1138 |
| 03 · Keset | 25% | 0,5629 | 0,6619 | 0,0990 |
| 10 · Tanaman | 25% | 0,3860 | 0,7446 | 0,3585 |
| **Rata-rata** | **25%** | **0,4242** | **0,6147** | **0,1905** |

Selisih dihitung dari nilai asli di kolom `lpips_mask` pada [data eksperimen](laporan/2026-12-20/main.csv) sebelum dibulatkan ke empat angka di belakang koma.

**Dugaanku tentang perbedaan hasilnya.** Telea memperkirakan warna dari piksel di sekitarnya dengan rata-rata berbobot. Detail halus bisa ikut tercampur sehingga hasilnya terlihat buram, seperti garis pada foto keramik. Generator MI-GAN sudah dilatih dengan banyak gambar. Menurutku, pola yang dipelajarinya membantu menghasilkan detail seperti butiran dan pola permukaan yang terlihat lebih alami.

**Kenapa motif keset masih keliru?** Pada hasil MI-GAN, tekstur keset sekilas terlihat masuk akal, tetapi sebagian motif wajah berubah menjadi bercak biru dan hijau. [Program](src/quality.py#L49-L59) membandingkan fitur visual hasil rekonstruksi dengan foto asli, lalu merata-ratakan nilai LPIPS di dalam mask. Perbedaan pada bagian kecil seperti mata atau mulut bisa kurang terlihat dalam skor rata-rata ketika bagian lain lebih mirip dengan acuan.

Menurutku, LPIPS saja belum cukup untuk menilai apakah motif wajah kembali dengan tepat. Aku tetap perlu membandingkan bentuk dan posisi mata, mulut, serta garis wajah dengan foto asli.

### H3 · Perubahan SSIM saat mask diperbesar

**Keputusanku.** Hasilnya tidak mendukung H3. Aku awalnya menduga SSIM Telea akan turun paling banyak saat mask diperbesar dari 10% ke 40%. Dari 10 foto yang aku uji, rata-rata penurunan Telea berada di urutan kedua, hampir sama dengan MI-GAN. LaMa mengalami penurunan rata-rata paling kecil.

**Bukti pengukuran.** Untuk setiap foto, aku membandingkan SSIM di area mask 10% dengan SSIM di area mask 40%. Kolom 25% memperlihatkan perubahan di antara kedua ukuran tersebut.

| Metode | SSIM 10% | SSIM 25% | SSIM 40% | Rata-rata penurunan 10% ke 40% | Penurunan relatif |
|---|---:|---:|---:|---:|---:|
| Telea | 0,590895 | 0,565864 | 0,554125 | 0,036770 | 6,22% |
| MI-GAN | 0,480720 | 0,448476 | 0,442910 | 0,037810 | 7,87% |
| LaMa | 0,592842 | 0,577346 | 0,567406 | 0,025437 | 4,29% |

Rata-rata penurunan dihitung dari selisih SSIM 10% dikurangi SSIM 40% pada setiap foto, sesuai kriteria awal H3. Sebagai tambahan, penurunan relatif dihitung dengan membagi rata-rata penurunan dengan rata-rata SSIM pada mask 10%, lalu dikalikan 100%. Semua perhitungan memakai [skor tiap foto](laporan/2026-12-20/main.csv) sebelum pembulatan.

**Kenapa aku berhati-hati dengan selisihnya?** Rata-rata penurunan SSIM MI-GAN hanya 0,001040 lebih besar daripada Telea. Saat dicek per foto, selisihnya berubah arah. Pada foto seprei, SSIM Telea turun 0,114840 lebih banyak daripada MI-GAN. Sebaliknya, pada foto jendela, SSIM MI-GAN turun 0,151632 lebih banyak daripada Telea. Pada beberapa foto, SSIM justru naik. Dengan 10 foto dan hasil yang bervariasi, menurutku selisih rata-rata sekecil ini belum cukup untuk menyimpulkan bahwa MI-GAN secara umum lebih sensitif daripada Telea.

**Dugaanku tentang MI-GAN.** Semakin luas bagian yang tertutup, semakin banyak isi gambar yang harus ditebak generator dengan semakin sedikit petunjuk dari foto. Hasilnya bisa terlihat masuk akal meskipun bentuk atau detailnya berbeda dari foto asli.

### H4 · Kecepatan pemrosesan pada CPU Apple M4

**Keputusanku.** Hasilnya mendukung H4. Urutan kecepatannya persis seperti prediksiku pada ketiga ukuran mask. Telea paling cepat, disusul MI-GAN, lalu LaMa.

**Bukti pengukuran.** Tabel ini menunjukkan median waktu pemrosesan satu foto dalam detik. Setelah satu kali pemanasan, setiap konfigurasi diukur lima kali. Aku memakai median lima pengukuran untuk tiap foto, lalu mengambil median dari 10 foto. Rasio waktu dihitung dari [angka asli sebelum pembulatan](laporan/2026-12-20/timing.csv).

| Mask | Telea (detik) | MI-GAN (detik) | LaMa (detik) | MI-GAN ÷ Telea | LaMa ÷ MI-GAN |
|---|---:|---:|---:|---:|---:|
| 10% | 0,013 | 0,349 | 2,125 | 27,11× | 6,09× |
| 25% | 0,029 | 0,352 | 2,155 | 12,33× | 6,13× |
| 40% | 0,045 | 0,334 | 2,140 | 7,38× | 6,41× |

Pada mask 10%, Telea hanya membutuhkan 0,013 detik per foto. MI-GAN membutuhkan 0,349 detik dan LaMa 2,125 detik. Tergantung luas mask, waktu MI-GAN sekitar 7 sampai 27 kali waktu Telea. Waktu LaMa sekitar 6 kali waktu MI-GAN pada ketiga ukuran mask.

**Kenapa waktu Telea bertambah?** Telea mengisi piksel yang hilang dari tepi menuju tengah dengan menghitung warna dari piksel di sekitarnya. Makin luas mask, makin banyak piksel yang harus diisi. Saat luas mask naik dari 10% ke 25%, waktu Telea bertambah 15,7 milidetik. Dari 25% ke 40%, tambahannya 16,7 milidetik. Jadi, dalam rentang yang aku uji, kenaikan waktunya hampir sama untuk setiap tambahan 15 poin persentase luas mask.

Waktu MI-GAN dan LaMa relatif stabil. Pada ketiga percobaan, [program](src/engine.py#L49-L69) tetap mengirim gambar dan mask berukuran 512 × 512 piksel ke kedua model. Yang berubah hanya luas bagian yang ditutup.

**Batas kesimpulanku.** Aku baru menguji satu ukuran gambar dan satu implementasi tiap metode pada [Apple M4 dengan RAM 16 GB](laporan/2026-12-20/device.json). Urutannya mungkin sama pada CPU lain, tetapi aku belum bisa memastikan hasilnya berlaku untuk semua perangkat.

### H5 · Pengaruh radius Telea pada tekstur

**Keputusanku.** H5 tidak didukung. Sejak awal, aku menetapkan bahwa rata-rata SSIM di area mask 25% harus lebih rendah pada radius 9 daripada radius 3. Ternyata rata-ratanya justru naik sedikit, dari 0,426958 menjadi 0,429596. Selisihnya hanya 0,002638.

**Perbandingan tiap foto.** Aku memakai tiga foto bertekstur dengan posisi dan luas mask yang sama untuk setiap radius. Selisih dihitung dari [skor asli tiap foto](laporan/2026-12-20/ablation.csv) sebelum pembulatan. Nilai negatif berarti SSIM turun saat radius diperbesar.

| Foto | SSIM radius 3 | SSIM radius 9 | Selisih radius 9 − 3 |
|---|---:|---:|---:|
| 02 · Seprei | 0,663115 | 0,660060 | -0,003055 |
| 03 · Keset | 0,445013 | 0,448638 | +0,003625 |
| 10 · Tanaman | 0,172745 | 0,180090 | +0,007344 |
| **Rata-rata** | **0,426958** | **0,429596** | **+0,002638** |

Hanya satu dari tiga foto yang sesuai dengan dugaanku, yaitu seprei. Pada keset dan tanaman, SSIM justru naik. Kenaikan terbesar terjadi pada foto tanaman, meskipun skor SSIM-nya tetap paling rendah di antara ketiga foto.

**Kenapa radius yang lebih besar bisa membantu sekaligus mengurangi detail?** Pada [uji keramik dengan mask 10%](laporan/2026-12-22/perbandingan.png), aku melihat pola garis diagonal saat radiusnya kecil. Menurutku, saat Telea mengambil informasi dari lebih banyak piksel tetangga, perkiraan warnanya bisa lebih stabil dan garis seperti itu bisa berkurang. Di sisi lain, warna dari pola yang berbeda juga bisa ikut tercampur sehingga detail halus memudar. Contoh keramik ini terpisah dari tiga foto yang dipakai untuk menguji H5.

**Kenapa SSIM dan LPIPS menunjukkan kecenderungan berbeda?** Berikut [rata-rata kedua metrik](laporan/2026-12-20/radius.csv) di area mask 25% untuk tiga foto bertekstur.

| Radius Telea (piksel) | SSIM | LPIPS |
|---:|---:|---:|
| 1 | 0,342133 | 0,510889 |
| 3 | 0,426958 | 0,614707 |
| 5 | 0,429135 | 0,634286 |
| 7 | 0,429532 | 0,646050 |
| 9 | 0,429596 | 0,657455 |

SSIM membandingkan kecerahan, kontras, dan struktur di area kecil. Kenaikan paling besar terjadi dari radius 1 ke 3. Dari radius 3 ke 5, SSIM hanya naik sekitar 0,0022. Pada dua langkah berikutnya, kenaikannya masing-masing kurang dari 0,0005.

LPIPS membandingkan fitur visual yang dipelajari jaringan saraf. Nilainya terus naik saat radius diperbesar, artinya hasilnya makin jauh dari acuan menurut metrik ini. Menurutku, tren itu sejalan dengan dugaan bahwa tekstur halus bisa memudar, meskipun LPIPS saja belum bisa memastikan penyebabnya. Keputusan H5 tetap mengikuti kriteria SSIM yang aku tetapkan sebelum eksperimen.

**Radius yang aku pilih.** Menurutku, radius 3 piksel menjadi pilihan kompromi untuk tiga foto ini. SSIM-nya sudah mendekati radius 9 dan LPIPS-nya lebih rendah. Radius 1 punya LPIPS terendah, tetapi SSIM-nya juga paling rendah. Aku tetap perlu melihat hasil fotonya untuk mengecek apakah pola dan detail yang penting masih terlihat.

## Ringkasan lima hipotesis

| Hipotesis | Keputusan | Bukti utama |
|---|---|---|
| H1 · LaMa paling baik menjaga struktur pada mask 40% | Didukung pada tiga foto uji | Rata-rata SSIM LaMa tertinggi (0,5551). Selisih dengan Telea kecil pada tangga dan jendela, tetapi lebih besar pada pagar. |
| H2 · Tekstur MI-GAN lebih mirip acuan daripada Telea pada mask 25% | Didukung | LPIPS MI-GAN lebih rendah pada ketiga foto. Rata-ratanya 0,4242 untuk MI-GAN dan 0,6147 untuk Telea. |
| H3 · SSIM Telea turun paling banyak dari mask 10% ke 40% | Tidak didukung | Penurunan rata-rata MI-GAN (0,037810) sedikit lebih besar daripada Telea (0,036770). |
| H4 · Urutan tercepat di CPU Apple M4 adalah Telea, MI-GAN, lalu LaMa | Didukung | Urutan median waktu sama pada mask 10%, 25%, dan 40%. |
| H5 · SSIM tekstur pada mask 25% lebih rendah dengan radius 9 daripada radius 3 | Tidak didukung | Rata-rata SSIM naik dari 0,426958 pada radius 3 menjadi 0,429596 pada radius 9. |
