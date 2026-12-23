  let worker;
  async function preparePhoto(file) {
    const image = await createImageBitmap(file).catch(() => {
      throw Error('Foto tidak terbaca. Coba JPG, PNG atau WebP.');
    });
    const square = document.createElement('canvas');
    square.width = square.height = 512;
    const g = square.getContext('2d');
    const n = Math.min(image.width, image.height);
    g.fillStyle = 'black';
    g.fillRect(0,0,512,512);
    g.imageSmoothingQuality = 'high';
    g.drawImage(image,(image.width-n)/2,(image.height-n)/2,n,n,0,0,512,512);
    image.close();
    return new Promise(resolve => square.toBlob(resolve,'image/png'));
  }

  function predictPhoto() {
    const buffer = document.createElement('canvas');
    buffer.width = buffer.height = 512;
    const g = buffer.getContext('2d');
    g.drawImage(source,0,0);
    const rgba = g.getImageData(0,0,512,512).data;
    return new Promise((resolve,reject) => {
      if (!worker) worker = new Worker('./inference.js');
      function fail(reason) {
        worker.terminate();
        worker = null;
        reject(Error(reason));
      }
      worker.onerror = () => fail('Model tidak bisa dimuat. Coba lagi dengan koneksi stabil di laptop.');
      worker.onmessage = ({data}) => {
        if (data.progress) return message(data.progress);
        if (data.error) return fail(data.error);
        for (const row of data.rows) {
          g.putImageData(new ImageData(row.pixels,512,512),0,0);
          row.png = buffer.toDataURL().split(',')[1];
        }
        resolve(data.rows);
      };
      worker.postMessage({rgba,x,y,side,radius:Number(radius.value)},[rgba.buffer]);
    });
  }
