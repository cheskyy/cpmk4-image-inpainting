# Latihan membaca tiga kasus

**22 Desember 2026 · Bahan belajar dari uji tambahan**
Buka [notebook bagian C](../../Latihan_Analisis.ipynb) untuk melihat kode dan menjalankan ulang pengukuran. Tabel H1–H5 tetap memakai [arsip 20 Desember](../2026-12-20/).

![Tiga uji dengan acuan pada kolom terakhir](perbandingan.png)

## Cara membaca gambar

Lihat acuan paling kanan dulu. Pilih satu detail, lalu cari posisi yang sama di tiga gambar di sebelah kirinya. Tiap potongan menampilkan 212 × 212 piksel agar konteks di tepi masih terlihat. Skor SSIM merangkum 162 × 162 piksel di tengah. Titik yang dinilai sama pada keempat gambar dalam satu baris.

| Foto | Yang tetap | Yang berubah | Detail yang bisa ditelusuri |
|---|---|---|---|
| Tangga | MI-GAN dan posisi tengah | Mask 10%, 25%, 40% | Posisi anak tangga dan ruang kosong di antaranya |
| Keset | MI-GAN dan posisi tengah | Mask 10%, 25%, 40% | Letak mata, garis wajah dan warna motif |
| Keramik | Telea dan mask 10% | Radius 1, 3, 9 piksel | Apakah garis yang masuk dari kiri bertemu ujung di kanan? |

**Kenapa hasil bisa tampak alami tetapi berbeda dari acuan?** Bayangkan sebagian pola kain tertutup. Ada beberapa pola yang bisa menyambung ke bagian yang masih terlihat. MI-GAN belajar memperkirakan suatu isian dari contoh gambar saat pelatihan. Saat mengerjakan foto baru, model hanya menerima gambar yang dikosongkan dan mask. Model tidak bisa mengambil kembali piksel asli yang tersembunyi. Satu foto yang tampak wajar bisa berbeda dari foto yang sebenarnya.

**Kenapa radius perlu diuji?** Telea mengisi dari tepi ke tengah. Untuk memperkirakan warna satu titik, program memakai informasi dari tetangga yang sudah diketahui. Radius mengatur jangkauannya. Bayangkan satu garis tipis di antara dua bidang berwarna serupa. Coba pikirkan berapa banyak tetangga yang berasal dari garis dan berapa banyak yang berasal dari bidang di sekitarnya saat radius berubah.

**Apa arti SSIM di sini?** SSIM merangkum kemiripan pola lokal di seluruh daerah yang dinilai. Satu garis tipis hanya menempati sebagian kecil daerah itu. Cocokkan angka dengan detail yang dipilih. Tidak ada ambang SSIM dalam rancangan ini yang otomatis menyatakan suatu objek berhasil dipulihkan. Pengukuran ini memakai jendela lokal yang juga dapat mencakup piksel tepat di luar area tengah.

## Memeriksa lima hipotesis

Baca kembali [kriteria yang dicatat sebelum eksperimen](../../HIPOTESIS.md). Kolom berikut membantu mengecek angka saat menyampaikan alasan.

| Kode | Angka yang diperiksa | Cara membaca |
|---|---|---|
| H1 | SSIM struktur pada 40% untuk Telea 0,4463, LaMa 0,5551, MI-GAN 0,3361 | Bandingkan LaMa dengan kedua metode lain. Cek lagi per foto pada tangga, jendela dan pagar. |
| H2 | LPIPS tekstur pada 25% untuk Telea 0,6147 dan MI-GAN 0,4242 | Makin rendah LPIPS, makin dekat ciri visualnya ke acuan. Angka ini tidak mengukur kecepatan. |
| H3 | Selisih SSIM 10% dikurangi 40% untuk Telea 0,036770, LaMa 0,025437, MI-GAN 0,037810 | Selisih positif berarti turun. Gunakan enam angka di belakang koma untuk membandingkan penurunan. |
| H4 | Waktu dalam detik pada [tabel utama](../2026-12-20/summary.csv), kelompok semua | Urutkan dari waktu terkecil pada setiap ukuran. Persentase mask menunjukkan luas lubang. |
| H5 | SSIM tekstur radius 3 sebesar 0,426958 dan radius 9 sebesar 0,429596 | Perhatikan arah perbandingan. Kriterianya meminta radius 9 lebih rendah. Gunakan kelompok tekstur pada mask 25%. Uji keramik di atas memakai mask 10%. |

Untuk menulis jawaban, pisahkan pengamatan, dugaan penyebab dan cara menguji. Sebutkan satu detail yang dapat diperiksa, satu konsep dari metode, lalu satu perubahan yang bisa dicoba tanpa mengubah hal lain. Jelaskan detail apa yang harus kembali sebelum menganggap hasilnya membaik.

## Cara mengulang

Setelah menjalankan `python run_all.py`, jalankan bagian C di notebook. Untuk MI-GAN, kode membaca hasil tiga mask yang sudah tersimpan. Untuk Telea, kode menghitung ulang tiga radius dan memeriksa apakah radius 3 sama persis dengan hasil utama. Setiap percobaan juga memastikan piksel di luar mask tetap identik dengan acuan.

Rujukan metode tersedia di [kode inferensi](../../src/engine.py#L49-L69), [perhitungan skor](../../src/quality.py#L35-L64) dan [README](../../README.md#metode).
