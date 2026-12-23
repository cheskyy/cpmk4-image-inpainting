# Image inpainting dengan Telea, LaMa dan MI-GAN

**Chelsea · 5054241010** · Visi Komputer ITS (EA234503) · CPMK 4 · Track I

Kalau bagian tengah foto dihapus, seberapa mirip hasil pemulihannya dengan foto asli? Saya menguji tiga metode pada **10 foto pribadi**. Saya membuat tiga salinan tiap foto dan menutup bagian tengahnya dengan kotak seluas 10%, 25% atau 40% dari foto. Kotak ini disebut *mask*.

**LaMa mendapat 74 dari 110 suara** saat responden memilih hasil yang terlihat paling alami. **Telea paling cepat** pada ketiga ukuran mask di CPU Apple M4. Pada foto tangga, 10 dari 11 orang justru memilih MI-GAN, meski sebagian anak tangga hilang.

[Demo di VS Code](#demo-di-vs-code) · [Hasil dan survei](#hasil-dan-survei) · [Hipotesis](#lima-hipotesis) · [Cara menjalankan ulang](#menjalankan-ulang-eksperimen) · [Isi repo](#isi-repo)

## Mulai dari sini

| Saya ingin… | Buka |
|---|---|
| Mencoba foto dari luar dataset | [Uji foto baru di Mac](#uji-foto-baru-di-mac) |
| Melihat perbandingan foto | [Galeri interaktif](#galeri-interaktif) atau [30 gambar di GitHub](laporan/galeri/) |
| Menyiapkan presentasi | [PowerPoint dengan catatan pembicara](presentation/CPMK4_5054241010.pptx) · [PDF 14 slide](presentation/CPMK4_5054241010.pdf) |
| Membaca pembahasan | [Laporan PDF](laporan/Laporan_CPMK4_5054241010.pdf) · [Analisis lengkap H1–H5](HIPOTESIS.md#perbandingan-hipotesis-dengan-hasil-eksperimen) |
| Berlatih demo | [Notebook demo](Demo_CPMK4.ipynb) · [Panduan 7 menit dan penjelasan kode](PANDUAN_DEMO.md) |
| Memeriksa kelengkapan tugas | [Daftar pemeriksaan](STATUS_CPMK4.md) · [Logbook](LOGBOOK.md) · [Deklarasi AI](AI_DECLARATION.md) |

## Galeri interaktif

![Seprei dengan mask 25%. Dari kiri ke kanan terlihat masukan, hasil Telea, LaMa, MI-GAN dan foto asli.](laporan/galeri/02_25.jpg)

**Contoh seprei dengan mask 25%.** Perhatikan garis merah dan putih yang terpotong oleh kotak hitam di kolom pertama. Bandingkan tiga hasil di tengah dengan acuan paling kanan. Baris bawah memperbesar bagian dalam kotak kuning **4 kali**.

**Di GitHub**, buka [folder galeri](laporan/galeri/) untuk melihat gambar satu per satu. **Di Mac**, unduh atau kloning seluruh repo agar [galeri HTML](laporan/index.html) bisa menemukan gambar dan tabelnya. Jalankan perintah ini dari folder proyek tanpa perlu memasang Python atau mengunduh model.

```bash
open laporan/index.html
```

1. Pilih **Foto** dan **Luas mask**. Klik gambar untuk melihat ukuran penuh.
2. Pilih **Data** untuk membuka enam tabel pengukuran. Coba pilih **Per kelompok**, lalu ketik `struktur 40%` untuk melihat tiga metode yang dibandingkan pada H1.
3. Pilih **Unduh CSV** untuk menyimpan seluruh tabel dengan angka asli, termasuk baris yang tersembunyi oleh pencarian.

Di VS Code, galeri yang sama bisa dibuka lewat **⌘⇧P → Tasks: Run Task → CPMK 4 · Buka galeri tugas**.

## Uji foto baru di Mac

1. Klik dua kali [Uji_Foto.command](Uji_Foto.command) di Finder. Halaman **Uji foto baru** akan terbuka di browser. Biarkan Terminal tetap terbuka. Di VS Code, kamu juga bisa menjalankan tugas **CPMK 4 · Uji foto baru**.
2. Klik **Pilih foto** atau tarik satu JPG, PNG, WebP atau HEIC ke kotak pratinjau. Batasnya 25 MB dan 52 megapiksel. Seperti di notebook, bagian tengah foto dipotong menjadi persegi 512 × 512 piksel.
3. Pilih mask **10%, 25% atau 40%**. Geser kotak hitam ke objek yang mau diuji. Untuk meniru pengaturan tugas, gunakan posisi tengah dan radius Telea **3 px**.
4. Klik **Bandingkan 3 metode**. Klik gambar untuk memperbesar dan mengunduhnya, atau pilih **Unduh perbandingan**. Untuk mencoba foto berikutnya, klik **Ganti foto**.

Foto dan skor diproses di memori Mac. Percobaan ini tidak mengubah foto asli, CSV, survei, atau arsip 10 foto tugas. Waktu di tabel adalah waktu prediksi sekali jalan. Pengukuran di arsip memakai median beberapa pengulangan.

Kedua halaman `laporan/index.html` dan `results/index.html` punya tab uji. Jika dibuka lewat Finder atau Live Server di port 5500, aktifkan dulu server lokal dengan peluncur di atas. Tekan **Ctrl+C** di Terminal untuk menghentikannya.

Jika baru mengunduh proyek, jalankan `bash setup.sh` sekali dari folder proyek untuk menyiapkan Python dan model. Setelah itu uji foto bisa berjalan tanpa internet. Untuk membuka demo dari Terminal, jalankan `.venv/bin/python uji_foto.py`.

## Demo di VS Code

**Jika proyek sudah terpasang**, langsung buka [Demo_CPMK4.ipynb](Demo_CPMK4.ipynb). Untuk instalasi pertama di Mac, ikuti [langkah persiapan](#persiapan-pertama) terlebih dahulu.

1. **Muat model.** Pilih kernel **CPMK4 Inpainting (Python 3.11)** atau `.venv/bin/python`. Jalankan sel pertama dengan **Shift + Enter**.
2. **Pilih foto.** Contoh awal memakai keramik. Untuk foto baru, ganti `FOTO` di bagian 2. Pilih salah satu cara membuat mask sesuai masukan yang tersedia.
   - **Hanya foto** — Gunakan `MASK = None` dan atur `PERSEN` ke 10, 25 atau 40.
   - **Foto dan mask dari dosen** — Isi `MASK` dengan lokasi berkas mask yang seukuran dengan foto. Area putih akan diisi. Gunakan `BALIK = True` jika lubangnya berwarna hitam.
3. **Bandingkan hasil.** Periksa posisi mask, lalu jalankan bagian 3 untuk melihat tiga hasil dan waktunya. Di bagian 4, ubah `RADIUS` untuk membandingkan Telea dengan radius awal 3 piksel.
4. **Jelaskan hasil.** Bagian 5 dan 6 menampilkan skor serta survei dari arsip tugas. Angka tersebut tetap merujuk pada 10 foto awal meskipun foto demo diganti.

<details>
<summary><strong>Alternatif lewat Terminal · coba foto tangga dengan mask 40%</strong></summary>

Jalankan dari folder proyek setelah instalasi. Perintah ini menyimpan empat gambar berdampingan di `results/demo/comparison.png`.

```bash
source .venv/bin/activate
python demo.py --image data/raw/01_asli/05_tangga.heic --percent 40 --radius 3
open results/demo/comparison.png
```

Untuk memakai berkas mask sendiri, lihat [contoh masukan baru](PANDUAN_TEKNIS.md#demo-input-baru).

</details>

## Metode

Ketiga metode menerima foto yang bagian tengahnya sudah dikosongkan dan lokasi mask yang sama. Foto utuh disimpan terpisah sebagai acuan untuk menghitung skor.

| Metode | Cara mengisi bagian yang hilang |
|---|---|
| **Telea** | Mulai dari tepi lubang, lalu bergerak ke tengah. Warna setiap piksel diperkirakan dari piksel di sekitarnya. Radius menentukan seberapa jauh Telea mencari tetangga. |
| **LaMa** | Memadukan detail di sekitar lubang dengan pola dari bagian foto yang berjauhan. Contohnya, garis pagar di kiri dan kanan bisa membantu memperkirakan sambungan di tengah. |
| **MI-GAN** | Memakai pola yang dipelajari saat pelatihan untuk memperkirakan warna, bentuk dan tekstur. Detail yang terlihat alami masih bisa berbeda dari foto asli. |

### Cara membuat mask

Saya menyesuaikan orientasi foto lalu membuat salinan berukuran **512 × 512 piksel**. Persentase mask menunjukkan **luas** bagian yang ditutup. Untuk mask 25%, panjang sisinya setengah lebar gambar, yaitu 256 piksel.

| Target luas | Ukuran kotak di tengah |
|---|---|
| 10% | 162 × 162 piksel |
| 25% | 256 × 256 piksel |
| 40% | 324 × 324 piksel |

[Fungsi `square`](src/engine.py#L25-L30) membulatkan panjang sisi ke piksel terdekat. [Data per foto](laporan/2026-12-20/main.csv) mencatat luas sebenarnya di kolom `actual_percent`.

## Hasil dan survei

### Perbandingan pada mask 25%

Tabel ini merangkum **10 foto**. Tiga skor pertama hanya mengukur bagian yang ditutup. Baris terakhir menunjukkan median waktu pemrosesan satu foto di CPU Apple M4.

| Ukuran | Telea | LaMa | MI-GAN |
|---|---:|---:|---:|
| PSNR ↑ (dB) | 17,32 | **19,67** | 15,27 |
| SSIM ↑ | 0,5659 | **0,5773** | 0,4485 |
| LPIPS ↓ | 0,4939 | **0,2639** | 0,3886 |
| Waktu ↓ (detik) | **0,029** | 2,155 | 0,352 |

- **PSNR ↑** makin tinggi jika kesalahan nilai piksel makin kecil.
- **SSIM ↑** makin tinggi jika kecerahan, kontras dan struktur lokal makin mirip dengan acuan.
- **LPIPS ↓** makin rendah jika fitur visual hasil pemulihan makin dekat dengan acuan.

Pada kondisi ini, LaMa unggul pada ketiga skor. Telea membutuhkan waktu paling singkat. [Tabel lengkap](laporan/2026-12-20/summary.csv) juga memuat mask 10% dan 40%, serta skor seluruh foto.

### Apa yang dipilih responden?

Sebelas responden masing-masing menilai 10 foto. Mereka memilih satu dari tiga versi yang paling alami tanpa melihat nama metode atau foto asli. Urutan A, B dan C diacak per soal.

| Metode | Suara | Persentase |
|---|---:|---:|
| LaMa | 74 | 67,3% |
| MI-GAN | 35 | 31,8% |
| Telea | 1 | 0,9% |

**Mengapa pilihan responden bisa berbeda dari skor?** Survei menilai kesan alami, sedangkan skor membandingkan hasil dengan foto asli. Pada [foto tangga](laporan/galeri/05_40.jpg), MI-GAN mendapat 10 suara meskipun sebagian bentuk tangga tidak kembali. Survei hanya menanyakan pilihan, sehingga alasan setiap responden tidak diketahui.

[Prosedur survei](SURVEI.md) · [Rekap suara per soal](laporan/2026-12-21/suara.csv) · [Grafik survei](laporan/2026-12-21/survei.png)

## Lima hipotesis

Saya mencatat [prediksi dan kriteria awal](HIPOTESIS.md#prediksi-dan-kriteria-pengujian) sebelum menguji foto pribadi. **H1, H2 dan H4 didukung** pada data ini. H3 dan H5 tidak didukung.

| Prediksi | Keputusan | Bukti utama |
|---|---|---|
| **H1** · LaMa paling baik menjaga struktur pada mask 40%. | Didukung | Pada tiga foto struktur, SSIM LaMa 0,5551, Telea 0,4463 dan MI-GAN 0,3361. Selisih terbesar ada pada pagar. |
| **H2** · Tekstur MI-GAN lebih mirip acuan daripada Telea pada mask 25%. | Didukung | Pada tiga foto bertekstur, LPIPS MI-GAN 0,4242 dan Telea 0,6147. |
| **H3** · SSIM Telea turun paling banyak dari mask 10% ke 40%. | Tidak didukung | MI-GAN turun 0,037810 dan Telea 0,036770. Selisihnya hanya 0,001040. |
| **H4** · Telea paling cepat, disusul MI-GAN dan LaMa. | Didukung | Urutannya sama pada ketiga ukuran mask di CPU M4. |
| **H5** · SSIM tekstur turun saat radius Telea naik dari 3 ke 9 piksel. | Tidak didukung | Pada mask 25%, rata-rata SSIM tiga foto bertekstur justru naik dari 0,426958 menjadi 0,429596. |

**Mengapa angka H2 dan H5 berbeda dari tabel utama?** Keduanya khusus untuk seprei, keset dan tanaman. H1 memakai tangga, jendela teralis dan pagar. H3 dan H4 memakai semua foto. Hasil kelompok kecil ini perlu dibaca sesuai objek yang diuji.

### Tiga kasus gagal

Klik nama foto untuk membandingkan hasil dengan acuan. Saya sudah membandingkan tiga ukuran mask pada tangga. Usulan perbaikan untuk keset dan keramik masih perlu diuji.

| Foto dan metode | Yang saya lihat | Ide perbaikan |
|---|---|---|
| [Tangga 40%](laporan/galeri/05_40.jpg) · MI-GAN | Sebagian anak tangga hilang. Mask menutupi bentuk dan posisi yang dibutuhkan untuk menyusun tangga kembali. | Bandingkan dengan mask 10% dan periksa posisi anak tangga serta jarak di antaranya. |
| [Keset 25%](laporan/galeri/03_25.jpg) · MI-GAN | Motif wajah memudar. Sebagian mata dan mulut berubah menjadi bercak warna. | Perkirakan garis wajah terlebih dahulu, lalu isi warna dan tekstur. |
| [Keramik 10%](laporan/galeri/01_10.jpg) · Telea | Garis sambungan yang tipis memudar ketika warnanya bercampur dengan warna keramik. | Sambungkan kedua ujung garis di tepi mask sebelum mengisi warna keramik. |

[Perbandingan tiga uji tambahan](laporan/2026-12-22/perbandingan.png) · [Cara membaca gambar](laporan/2026-12-22/) · [Notebook latihan analisis](Latihan_Analisis.ipynb)

## Menjalankan ulang eksperimen

### Persiapan pertama

Proyek diuji di **macOS, Apple M4, RAM 16 GB, Python 3.11**. Siapkan `uv`, `curl`, `shasum` dan koneksi internet. Setelah mengunduh repo, buka folder yang berisi `setup.sh` di Terminal.

```bash
./setup.sh
```

Skrip membuat lingkungan Python di `.venv/`, memasang dependensi, mengunduh bobot LaMa dan MI-GAN, serta menyiapkan LPIPS. Bobot model tersimpan lokal di `models/`.

### Eksperimen lengkap

**Simpan dulu hasil lokal yang ingin dipertahankan.** Proses ini dapat menimpa isi `results/`. Arsip tugas di `laporan/` tetap tersimpan.

```bash
source .venv/bin/activate
python run_all.py
open results/index.html
```

Program memeriksa foto dan bobot model, membuat mask, menjalankan tiga metode, lalu menyusun gambar, tabel dan grafik. Rekap survei berasal dari jawaban Google Forms yang diolah [secara terpisah](SURVEI.md).

<details>
<summary><strong>Rincian pengukuran dan cara memeriksa hasil</strong></summary>

- **90 hasil utama** berasal dari 10 foto × 3 ukuran mask × 3 metode.
- **50 hasil uji radius** berasal dari 10 foto × 5 radius Telea (1, 3, 5, 7 dan 9 piksel) pada mask 25%. Sepuluh hasil radius 3 sudah termasuk dalam eksperimen utama, sehingga ada **130 konfigurasi unik**.
- **Waktu** diukur setelah satu pemanasan. Saya mengambil median lima pengulangan untuk setiap foto, lalu median antarfoto. Pemuatan model, baca berkas, penyimpanan dan perhitungan skor berada di luar pengukuran.
- **Pengaturan** menggunakan CPU, empat thread ONNX dan seed 1010. Waktu dapat berubah saat pengujian diulang. Lihat [konfigurasi perangkat](laporan/2026-12-20/device.json).

Setelah lingkungan Python aktif, jalankan tes dari folder proyek.

```bash
python -m unittest discover -s tests -v
```

Jika hasil lokal belum dibuat, sebagian tes akan dilewati. Untuk membuat ulang HTML dari data lokal yang sudah lengkap tanpa menjalankan model, gunakan `python -m src.report`.

[Skor per foto](laporan/2026-12-20/main.csv) · [Waktu mentah](laporan/2026-12-20/timing.csv) · [Uji radius](laporan/2026-12-20/ablation.csv) · [Rata-rata radius](laporan/2026-12-20/radius.csv) · [Grafik](laporan/2026-12-20/ablation.png)

</details>

## Penugasan dari NRP

Tiga digit terakhir NRP **5054241010** adalah **010**. Saya membacanya dari kanan sesuai ketentuan tugas.

| Digit | Ketentuan | Penerapan |
|---|---|---|
| D1 = 0 | Angka genap | Track I, *image inpainting* dengan Telea dan LaMa. |
| D2 = 1 | Sisa pembagian dengan 3 adalah 1 | Tambahkan satu model yang sudah dilatih. Saya memilih MI-GAN. |
| D3 = 0 | Sisa pembagian dengan 3 adalah 0 | Mask persegi di tengah foto dengan luas 10%, 25% dan 40%. |

## Data dan izin

Saya memotret sendiri [10 foto utama](data/raw/01_asli/) dan [10 foto pendamping](data/raw/02_5054241010/). Setiap foto pendamping memperlihatkan kertas bertuliskan NRP dan tanggal di lokasi yang sama. **Hanya saya yang terlihat**, termasuk tangan yang memegang kertas. Eksperimen menggunakan 10 foto utama.

File HEIC asli beserta metadata kamera (EXIF) disimpan di repositori privat. Foto pendamping, NRP dan informasi lokasi tidak untuk dibagikan ke publik.

## Isi repo

| Lokasi | Kegunaan |
|---|---|
| [laporan/](laporan/) | Laporan final, [template awal](laporan/Template_Laporan_CPMK4_5054241010.pdf), galeri dan arsip pengukuran. |
| [presentation/](presentation/) | Slide PowerPoint dan PDF presentasi. |
| [data/raw/](data/raw/) | Foto asli dan bukti pemotretan. |
| [src/engine.py](src/engine.py) · [src/generate.py](src/generate.py) | Pembuatan mask, pemrosesan gambar dan pengukuran waktu. |
| [src/quality.py](src/quality.py) · [src/evaluate.py](src/evaluate.py) | Perhitungan dan rekap skor. |
| [src/grids.py](src/grids.py) · [src/report.py](src/report.py) | Gambar perbandingan dan galeri HTML. |
| [run_all.py](run_all.py) · [demo.py](demo.py) · [tests/](tests/) | Eksperimen lengkap, demo satu foto dan pengujian otomatis. |
| [requirements.txt](requirements.txt) · [requirements-demo.txt](requirements-demo.txt) | Paket Python yang diperlukan untuk eksperimen dan demo. |

[Panduan teknis dan sumber model](PANDUAN_TEKNIS.md) · [Kembali ke atas](#image-inpainting-dengan-telea-lama-dan-mi-gan)
