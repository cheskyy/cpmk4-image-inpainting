// Foto baru memakai model lokal yang sama dengan notebook. Arsip tetap bisa dibuka luring.
(() => {
  const $ = id => document.getElementById(id);
  const api = 'http://127.0.0.1:8765/api/';
  const canvas = $('mask-preview'), ctx = canvas.getContext('2d');
  const areas = [...document.querySelectorAll('#areas button')];
  const modes = [...document.querySelectorAll('#modes a')];
  const radius = $('trial-radius'), status = $('trial-status');
  const zone = document.querySelector('.canvas-box');
  const heading = document.querySelector('.intro h1');
  const intro = document.querySelector('.intro p');
  const edition = document.querySelector('.intro .kicker');
  const original = [heading.textContent, intro.textContent, edition.textContent];
  const titles = {telea:'Telea', lama:'LaMa', migan:'MI-GAN'};
  let source, blob, busy = false, online = false;
  let percent = 25, x = 128, y = 128, side = 256;

  function message(text, error = false) {
    status.classList.toggle('error', error);
    status.textContent = text;
  }

  function lock(value) {
    busy = value;
    for (const control of [...areas, radius, $('pick'), $('upload'), $('center')]) {
      control.disabled = busy;
    }
    $('run').disabled = busy || !source || !online;
    $('coba').setAttribute('aria-busy', String(busy));
  }

  async function check() {
    try {
      const res = await fetch(api + 'status', {cache:'no-store'});
      online = res.ok && (await res.json()).app === 'cpmk4';
    } catch { online = false; }
    $('offline').hidden = online;
    lock(busy);
    if (!online) message('Pemrosesan di Mac belum aktif.', true);
    else if (status.classList.contains('error')) message('');
  }

  function switchMode() {
    const trial = location.hash === '#coba';
    const changed = $('coba').hidden === trial;
    $('coba').hidden = !trial;
    $('galeri').hidden = trial;
    modes.forEach((link, i) => link.setAttribute('aria-current', String(i === Number(trial))));
    edition.textContent = trial ? 'Demo lokal · Foto pilihanmu' : original[2];
    heading.textContent = trial ? 'Uji foto baru' : original[0];
    intro.textContent = trial ? 'Pilih foto dari Mac, atur bagian yang ditutup, lalu bandingkan hasil Telea, LaMa dan MI-GAN.' : original[1];
    if (trial) {
      check();
      requestAnimationFrame(() => window.scrollTo(0, 0));
    } else if (changed && location.hash) {
      const target = location.hash === '#galeri' ? $('modes') : $(location.hash.slice(1));
      if (target) requestAnimationFrame(() => target.scrollIntoView());
    }
  }
  $('modes').hidden = false;
  $('reconnect').onclick = check;
  window.addEventListener('hashchange', switchMode);
  switchMode();

  function invalidate() {
    $('comparison').hidden = true;
    $('photos').replaceChildren();
    $('live-scores').replaceChildren();
    $('save-grid').removeAttribute('href');
    $('zoom').querySelector('img').removeAttribute('src');
    $('zoom').querySelector('a').removeAttribute('href');
    message('');
  }

  function paint() {
    if (!source) return;
    ctx.drawImage(source, 0, 0);
    ctx.fillStyle = '#000';
    ctx.fillRect(x, y, side, side);
    ctx.strokeStyle = '#f9c149';
    ctx.lineWidth = 2;
    ctx.strokeRect(x + 1, y + 1, side - 2, side - 2);
  }

  function place(cx = 256, cy = 256) {
    const edge = v => Math.max(0, Math.min(512 - side, Math.round(v - side / 2)));
    x = edge(cx);
    y = edge(cy);
    invalidate();
    paint();
  }

  areas.forEach(button => button.onclick = () => {
    const cx = x + side / 2, cy = y + side / 2;
    percent = Number(button.dataset.area);
    side = Math.round(512 * Math.sqrt(percent / 100));
    areas.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    place(cx, cy);
  });
  $('center').onclick = () => place();
  radius.oninput = () => {
    $('pixels').value = radius.value + ' px';
    invalidate();
  };
  function move(event) {
    if (busy) return;
    const box = canvas.getBoundingClientRect();
    place((event.clientX - box.left) * 512 / box.width, (event.clientY - box.top) * 512 / box.height);
  }
  canvas.onpointerdown = event => {
    canvas.setPointerCapture(event.pointerId);
    move(event);
  };
  canvas.onpointermove = event => {
    if (canvas.hasPointerCapture(event.pointerId)) move(event);
  };
  canvas.onkeydown = event => {
    const dir = {ArrowUp:[0,-1], ArrowDown:[0,1], ArrowLeft:[-1,0], ArrowRight:[1,0]}[event.key];
    if (!dir || busy) return;
    event.preventDefault();
    const step = event.shiftKey ? 10 : 1;
    place(x + side / 2 + dir[0] * step, y + side / 2 + dir[1] * step);
  };

  async function send(path, file) {
    const res = await fetch(api + path, {
      method:'POST', headers:{'X-CPMK4':'1', 'Content-Type':'application/octet-stream'},
      body:file, redirect:'error'
    });
    if (!res.ok) throw new Error((await res.json()).error || 'Gagal memproses foto.');
    return res;
  }

  async function loadImage(url) {
    const img = new Image();
    img.src = url;
    await img.decode();
    return img;
  }

  async function handleError(error) {
    if (error instanceof TypeError) await check();
    if (online) message(error.message || 'Foto gagal diproses. Coba lagi.', true);
  }

  async function choose(file) {
    if (!file || busy) return;
    lock(true);
    invalidate();
    source = blob = null;
    canvas.hidden = true;
    ctx.clearRect(0, 0, 512, 512);
    $('dropzone').hidden = false;
    $('filename').textContent = 'Belum ada foto';
    $('pick').textContent = 'Pilih foto';
    try {
      if (!online) await check();
      if (!online) return;
      if (file.size > 25 * 1024 * 1024) throw new Error('Batas ukuran foto 25 MB.');
      message('Menyiapkan foto…');
      blob = await (await send('prepare', file)).blob();
      const url = URL.createObjectURL(blob);
      try { source = await loadImage(url); } finally { URL.revokeObjectURL(url); }
      $('filename').textContent = file.name;
      $('pick').textContent = 'Ganti foto';
      $('dropzone').hidden = true;
      canvas.hidden = false;
      place();
    } catch (error) { await handleError(error); }
    finally { lock(false); }
  }
  $('pick').onclick = () => $('upload').click();
  $('upload').onchange = event => {
    choose(event.target.files[0]);
    event.target.value = '';
  };
  zone.ondragover = event => { event.preventDefault(); zone.classList.add('dragging'); };
  zone.ondragleave = () => zone.classList.remove('dragging');
  zone.ondrop = event => {
    event.preventDefault();
    zone.classList.remove('dragging');
    choose(event.dataTransfer.files[0]);
  };

  const dialog = $('zoom');
  dialog.querySelector('button').onclick = () => dialog.close();
  function enlarge(img) {
    dialog.querySelector('strong').textContent = img.alt;
    dialog.querySelector('img').src = img.src;
    dialog.querySelector('img').alt = img.alt;
    const link = dialog.querySelector('a');
    link.href = img.src;
    link.download = img.alt + '.png';
    dialog.showModal();
  }

  async function display(rows) {
    const grid = document.createElement('canvas');
    grid.width = 5 * 524;
    grid.height = 610;
    const g = grid.getContext('2d');
    g.fillStyle = 'white';
    g.fillRect(0, 0, grid.width, grid.height);
    g.textAlign = 'center';
    const params = 'Mask ' + percent + '% · Posisi (' + x + ', ' + y + ') · Radius Telea ' + radius.value + ' px';
    $('params').textContent = params;
    g.fillStyle = '#132c3f';
    g.font = '24px system-ui';
    g.fillText(params, grid.width / 2, 595);
    g.font = 'bold 29px system-ui';

    // Hindari garis kuning pratinjau di masukan yang ditampilkan dan diunduh.
    ctx.fillStyle = 'black';
    ctx.fillRect(x, y, side, side);
    const input = canvas.toDataURL();
    ctx.drawImage(source, 0, 0);
    const ref = canvas.toDataURL();
    paint();
    const frames = [['Masukan', input], ...rows.map(r => [titles[r.method], 'data:image/png;base64,' + r.png]), ['Acuan', ref]];
    const images = await Promise.all(frames.map(item => loadImage(item[1])));
    images.forEach((img, i) => {
      img.alt = frames[i][0];
      const button = document.createElement('button');
      button.append(img, img.alt);
      button.onclick = () => enlarge(img);
      $('photos').append(button);
      g.fillText(img.alt, i * 524 + 262, 34);
      g.drawImage(img, i * 524 + 6, 48);
    });
    $('save-grid').href = grid.toDataURL();
    const fmt = (v, n) => v === null ? '∞' : v.toFixed(n).replace('.', ',');
    for (const row of rows) {
      const tr = $('live-scores').insertRow();
      const th = document.createElement('th');
      th.scope = 'row';
      th.textContent = titles[row.method];
      tr.append(th);
      for (const value of [fmt(row.psnr_mask, 2), fmt(row.ssim_mask, 4), fmt(row.lpips_mask, 4), fmt(row.seconds, 3)]) {
        tr.insertCell().textContent = value;
      }
    }
    $('comparison').hidden = false;
    if (!$('coba').hidden) $('comparison').scrollIntoView({block:'start'});
  }

  $('run').onclick = async () => {
    if (!source || busy) return;
    invalidate();
    lock(true);
    $('run').textContent = 'Memproses…';
    message('Menjalankan tiga metode dan menghitung skor. Uji pertama perlu waktu untuk memuat model.');
    try {
      const params = new URLSearchParams({percent, radius:radius.value, x, y});
      const response = await send('compare?' + params, blob);
      await display(await response.json());
      message('Selesai. Ubah mask atau radius untuk mencoba lagi.');
    } catch (error) { await handleError(error); }
    finally {
      $('run').textContent = 'Bandingkan 3 metode';
      lock(false);
    }
  };
})();
