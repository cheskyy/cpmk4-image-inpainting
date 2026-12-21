# Latihan demo inpainting

Buka [Demo_CPMK4.ipynb](Demo_CPMK4.ipynb). Pilih kernel **CPMK4 Inpainting (Python 3.11)**, lalu tekan **Shift + Enter** untuk menjalankan satu sel. Latihan awal dapat memakai contoh keramik. Saat demo, gunakan input yang diberikan dosen.

## Alur rekaman sekitar tujuh menit

Pastikan wajah dan suara terekam bersama layar. Matikan notifikasi dan hindari memperlihatkan identitas responden.

| Waktu | Yang ditampilkan |
|---|---|
| 0.00–0.40 | Perkenalkan diri, jelaskan tujuan mengisi bagian foto yang hilang dan alasan pemilihan tiga metode dari NRP. |
| 0.40–1.40 | Jalankan bagian 1 dan 2. Tunjukkan acuan latihan, mask dan input yang sudah dilubangi. |
| 1.40–3.10 | Buka fungsi `square` di [src/engine.py](src/engine.py#L25-L30). Jelaskan tiap baris dengan contoh 25%. |
| 3.10–4.30 | Jalankan bagian 3. Bandingkan hasil, perbesaran batas mask dan waktu setiap metode. |
| 4.30–5.40 | Buat prediksi sebelum mengubah radius Telea di bagian 4. Jalankan lalu bandingkan dengan radius 3. |
| 5.40–6.30 | Tampilkan bagian 5–6. Terangkan perbedaan skor terhadap acuan dan pilihan paling realistis dari responden. |
| 6.30–7.00 | Sampaikan temuanmu sendiri dan keterbatasan data. Periksa durasi akhir agar tidak melebihi 8 menit. |

## Satu fungsi inti, baris demi baris

| Baris | Arti saat luas mask 25% |
|---|---|
| 25 · `def square(percent)` | Fungsi menerima persentase **luas** yang akan dikosongkan. |
| 26 · `side` | Luas kotak adalah sisi kali sisi. Akar 0,25 adalah 0,5 sehingga panjang sisi kotak mencapai 512 × 0,5 = 256 piksel. |
| 27 · `lo` | Sisa lebar 512 − 256 dibagi dua. Kotak mulai di baris dan kolom 128 sehingga posisinya di tengah. |
| 28 · `np.zeros` | Buat peta berukuran 512 × 512 berisi angka nol. Tipe uint8 bisa menyimpan nilai 0–255. |
| 29 · `m[lo : lo + side, lo : lo + side] = 255` | Isi baris dan kolom 128 sampai 383 dengan putih. Batas akhir 384 tidak ikut. Jumlah titik putih 256 × 256 = 65.536. |
| 30 · `return m` | Kembalikan peta lokasi yang akan diisi. Foto aslinya masih utuh. |

**Mengapa di mask putih, tetapi di foto hitam?** Mask adalah peta. Putih berarti program harus mengisi area itu. Pada salinan gambar, nilai warna di lokasi tersebut dibuat nol agar model tidak melihat isi acuan. Nol pada ketiga kanal RGB terlihat hitam. Warna hitam alami di luar mask tetap dipertahankan.

Di [baris 49–53](src/engine.py#L49-L53), `src = image.copy()` membuat salinan. `src[m > 0] = 0` mengosongkan area putih. Jika nama metode adalah `telea`, OpenCV menjalankan `cv.inpaint` dengan gambar, mask, radius dan pilihan algoritma Telea. Metode ini mengisi dari batas ke dalam. Radius menentukan jangkauan tetangga yang dipakai saat memperkirakan warna. Ukuran lubang tetap sama saat radius diubah.

## Kalau dosen memberi berkas baru

- Isi `FOTO` dan `MASK` dengan lokasi berkas. Pastikan ukuran foto dan mask sama setelah orientasi. Periksa tampilan bagian 2. Jika hitam menandai lubang pada mask dari dosen, pilih `BALIK = True`.
- Jalankan bagian 3 dan 4. Jika ada mask eksternal, nilainya menentukan bentuk dan luas lubang. Untuk mencoba mask persegi otomatis, pilih `MASK = None` dan isi `PERSEN` dengan 10, 25 atau 40.
- Tanpa foto acuan utuh, kamu bisa menilai tampilan dan waktu proses. Angka bagian 5 dan 6 berasal dari eksperimen lama. Jangan menyebutnya sebagai skor foto baru.
- Jika notebook tidak tersambung, buka terminal di folder proyek. Contoh berikut memakai foto dan mask lokal setelah eksperimen dijalankan.

```bash
.venv/bin/python demo.py --image results/images/05_ref.png --mask results/images/mask_40.png --radius 3
open results/demo/comparison.png
```
