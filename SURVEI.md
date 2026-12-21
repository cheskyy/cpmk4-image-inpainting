# Penilaian gambar dengan Google Forms

[Rekap 11 respons lengkap, 21 Desember 2026](laporan/2026-12-21/README.md)

## Teks untuk responden

**Judul**
Mana yang terlihat paling alami? | Visi Komputer

**Deskripsi**
Halo! Aku butuh bantuanmu untuk menilai hasil pemulihan foto pada tugas Visi Komputer. Ada 10 pertanyaan. Di tiap gambar, kolom kiri menampilkan foto dan kolom kanan memperbesar bagian tengahnya. Bandingkan baris A, B, dan C. Pilih satu yang menurutmu paling terlihat seperti foto alami. Perhatikan apakah garis, warna, dan teksturnya menyambung dengan sekitarnya. Urutan hasil berubah di setiap soal. Tidak ada jawaban benar atau salah. Jawabanmu akan dihitung sebagai suara untuk tugas kuliah ini. Terima kasih!

**Pesan setelah mengirim**
Makasih banyak! Pilihanmu sudah tercatat 🙏

## Susunan Google Forms

Gunakan [Google Forms](https://forms.google.com/) dengan 10 pertanyaan pilihan ganda wajib. Matikan pengumpulan email dan jangan minta nama. Tambahkan gambar pada pertanyaan yang sesuai. Gunakan isi opsi persis A, B, C tanpa tambahan. Pertahankan pasangan label pada gambar. Cek pratinjau ponsel dan akses responden sebelum membagikan.

| Judul | Berkas dari results/survey/google_forms/ |
|---|---|
| Q01 · Hasil mana yang terlihat paling alami? | Q01.jpg |
| Q02 · Hasil mana yang terlihat paling alami? | Q02.jpg |
| Q03 · Hasil mana yang terlihat paling alami? | Q03.jpg |
| Q04 · Hasil mana yang terlihat paling alami? | Q04.jpg |
| Q05 · Hasil mana yang terlihat paling alami? | Q05.jpg |
| Q06 · Hasil mana yang terlihat paling alami? | Q06.jpg |
| Q07 · Hasil mana yang terlihat paling alami? | Q07.jpg |
| Q08 · Hasil mana yang terlihat paling alami? | Q08.jpg |
| Q09 · Hasil mana yang terlihat paling alami? | Q09.jpg |
| Q10 · Hasil mana yang terlihat paling alami? | Q10.jpg |

## Pesan ajakan

Selamat malam, gess! Boleh minta bantuannya buat isi survei tugas Viskom aku? Ada 10 gambar, tinggal pilih A, B, atau C yang menurut kalian paling natural. Nggak perlu tulis nama. Makasih banyak yaa 🙏

[Tempel tautan responden Google Forms di sini]

## Untuk pengolah suara saja

Gunakan satu ukuran per foto agar survei singkat. Mask 10% untuk 01, 04, 07. Mask 25% untuk 02, 03, 06, 10. Mask 40% untuk 05, 08, 09. Foto dan ukuran ini adalah sampel 10 dari 30 kondisi. Karena tiap foto hanya diuji pada satu ukuran dalam survei, suara tidak mengisolasi efek ukuran mask. Urutan metode diacak per soal dengan seed 1010 dan tetap untuk semua responden. Jangan membagikan kunci privat, folder data/raw, atau grid berlabel metode.

Kumpulkan jawaban dari minimal lima orang berbeda, satu respons per orang. Gunakan salah satu ekspor lengkap dari Forms atau Sheets. XLSX harus berisi satu lembar jawaban. Simpan data responden di luar Git. Skrip hanya memakai kolom Q01–Q10 untuk rekap, memeriksa semua pilihan, lalu menghitung suara per metode untuk setiap soal dan total. Lima respons lengkap menghasilkan 50 suara. Jumlah baris saja tidak menjamin kelima orang berbeda.

```bash
python count_votes.py "$HOME/Downloads/Survei Visi Komputer (Jawaban).xlsx"
# atau
python count_votes.py "/lokasi/tanggapan.csv"
# atau
python count_votes.py "/lokasi/tanggapan.zip"
```

Output ada di results/survey/suara.csv. Simpan salinan kunci dan gambar yang dipakai saat survei dibuka agar pemetaan tidak berubah.

Judul seperti `Q01_versi mana yang paling realistis?` juga terbaca. Nomor soal menentukan kunci meskipun urutan kolom berubah. Jika ada jawaban kosong, periksa nomor baris dan soal yang dilaporkan. Jangan menebak pilihan responden. File keluaran lama tidak diperbarui bila validasi gagal.

Sebelum melaporkan hasil, pastikan gambar tiap soal sesuai nomor Q01–Q10. Jumlah suara tiap soal harus sama dengan banyak respons lengkap. Total seluruh metode harus sepuluh kali jumlah respons lengkap. Persentase suara masing-masing metode dihitung terhadap total tersebut.
