# Versi browser

Galeri dan uji foto diterbitkan dari cabang `gh-pages`. Halaman memakai OpenCV.js untuk Telea serta ONNX Runtime Web untuk LaMa, MI-GAN dan LPIPS. Pemrosesan berjalan di Web Worker. Foto tidak dikirim ke server. Dua model inpainting diunduh dari Hugging Face lalu dicocokkan dengan SHA-256 di `checksums.txt`.

## Memperbarui galeri

Dari akar proyek, gunakan checkout terpisah untuk situs.

```bash
git fetch origin gh-pages
git worktree add --detach ../cpmk4-site origin/gh-pages
python -m src.report --archive
python web/build.py ../cpmk4-site
git -C ../cpmk4-site status
```

Berkas runtime di cabang situs berasal dari `@techstark/opencv-js@5.0.0-release.1` dan `onnxruntime-web@1.31.1`. Model `score.onnx` diekspor dari `src.quality.load_model()` dengan dua masukan RGB float32 berukuran 1 × 3 × 512 × 512, rentang −1 sampai 1 dan opset 17. Lisensi pustaka ada di folder `licenses` pada cabang situs.

Browser memotong persegi di tengah dan menyesuaikan ukuran dengan Canvas. Hasil bisa sedikit berbeda dari resampling Lanczos di notebook. Waktu browser mengukur proses tiap metode setelah model dimuat. Angka arsip tetap berasal dari eksperimen Python.
