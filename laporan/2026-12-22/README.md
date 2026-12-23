# Perbandingan area tengah

Kode pengukuran tersedia di [bagian C](../../Latihan_Analisis.ipynb). Tabel H1–H5 tetap memakai [arsip 20 Desember](../2026-12-20/).

![Tiga uji dengan acuan pada kolom terakhir](perbandingan.png)

## Cara membaca gambar

Foto acuan berada di kolom kanan. Tiap potongan menampilkan 212 × 212 piksel agar konteks di tepi masih terlihat. Skor SSIM merangkum 162 × 162 piksel di tengah. Titik yang dinilai sama pada keempat gambar dalam satu baris.

| Foto | Yang tetap | Yang berubah | Detail yang bisa ditelusuri |
|---|---|---|---|
| Tangga | MI-GAN dan posisi tengah | Mask 10%, 25%, 40% | Posisi anak tangga dan ruang kosong di antaranya |
| Keset | MI-GAN dan posisi tengah | Mask 10%, 25%, 40% | Letak mata, garis wajah dan warna motif |
| Keramik | Telea dan mask 10% | Radius 1, 3, 9 piksel | Apakah garis yang masuk dari kiri bertemu ujung di kanan? |
