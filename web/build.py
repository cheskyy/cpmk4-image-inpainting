"""Siapkan halaman statis di checkout gh-pages, tanpa menyalin data mentah."""
from pathlib import Path
import sys
from shutil import copy2,copytree

here=Path(__file__).resolve().parent
root=here.parent
out=Path(sys.argv[1])
out.mkdir(exist_ok=True)
report=root/'laporan'
for f in ['galeri','2026-12-20','2026-12-21']:
    copytree(report/f,out/f,dirs_exist_ok=True)
copy2(report/'Laporan_CPMK4_5054241010.pdf',out)
copy2(here/'inference.js',out)
(out/'.nojekyll').touch()
html=(report/'index.html').read_text()
def replace_block(start,end,replacement):
    global html
    i=html.index(start)
    html=html[:i]+replacement+'\n'+html[html.index(end,i):]
replace_block('  <div id="offline"', '  <div class="studio">','')
replace_block('  const api =', '  const canvas =','')
replace_block('  async function check()', '  function switchMode()', '')
replace_block('  async function send(', '  async function loadImage(', (here/'browser.js').read_text())
replace_block('  async function handleError(', '  async function choose(', '  function handleError(error) { message(error.message, true); }')
replace_block('      const params = new URLSearchParams', "      message('Selesai.", '      await display(await predictPhoto());')
for line in ["  $('reconnect').onclick = check;",'      check();','      if (!online) await check();','      if (!online) return;']:
    html=html.replace(line,'')
html=html.replace(', online = false','').replace(' || !online','')
html=html.replace("await (await send('prepare', file)).blob()", 'await preparePhoto(file)')
html=html.replace('Demo lokal · Foto pilihanmu','Uji langsung di browser').replace('Pilih foto dari Mac','Pilih foto dari perangkatmu')
html=html.replace('JPG, PNG, WebP atau HEIC','JPG, PNG atau WebP').replace('.webp,.heic,.heif','.webp')
html=html.replace('Foto dipotong dari tengah menjadi 512 × 512 piksel. File asli tetap utuh.', 'Foto dipotong menjadi 512 × 512 piksel dan diproses di browser tanpa diunggah. Uji pertama mengunduh sekitar 265 MB. Gunakan laptop dan koneksi stabil.')
html=html.replace('Uji coba ini hanya berjalan di Mac. Foto dan skornya tidak masuk ke arsip 10 foto, survei, atau GitHub.', 'Hasil foto baru terpisah dari arsip. Waktu proses bergantung pada perangkat dan browser.')
html=html.replace('Menjalankan tiga metode dan menghitung skor. Uji pertama perlu waktu untuk memuat model.', 'Memuat OpenCV dan ONNX Runtime…')
assert '127.0.0.1' not in html and 'send(' not in html
(out/'index.html').write_text(html)
