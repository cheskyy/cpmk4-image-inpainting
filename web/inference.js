// Model berjalan di worker agar galeri tetap responsif.
importScripts('ort.wasm.min.js', 'opencv.js');
ort.env.wasm.numThreads = 1;
const N = 512, size = N*N;
const urls = {
  lama: 'https://huggingface.co/Carve/LaMa-ONNX/resolve/main/lama_fp32.onnx',
  migan: 'https://huggingface.co/andraniksargsyan/migan/resolve/main/migan_pipeline_v2.onnx',
  score: 'score.onnx'
};
const hashes = {
  lama: '1faef5301d78db7dda502fe59966957ec4b79dd64e16f03ed96913c7a4eb68d6',
  migan: '6f1f3530a1a2324b19752018ce756088b07973cda8d7d890034ace5c8a48c40b'
};
const sessions = {};
async function model(key, label) {
  if (sessions[key]) return sessions[key];
  const res = await fetch(urls[key], {referrerPolicy:'no-referrer'});
  if (!res.ok) throw Error('Unduhan '+label+' gagal. Periksa koneksi dan coba lagi.');
  const total = Number(res.headers.get('content-length'));
  let bytes;
  if (total && !res.headers.get('content-encoding')) {
    const reader = res.body.getReader();
    bytes = new Uint8Array(total);
    let pos = 0, last = -1;
    while (true) {
      const {value,done} = await reader.read();
      if (done) break;
      bytes.set(value, pos);
      pos += value.length;
      const percent = Math.floor(pos*100/total);
      if (percent !== last) postMessage({progress:'Memuat '+label+' · '+percent+'%'});
      last = percent;
    }
  } else bytes = new Uint8Array(await res.arrayBuffer());
  if (hashes[key]) {
    const digest = new Uint8Array(await crypto.subtle.digest('SHA-256',bytes));
    if (Array.from(digest,b=>b.toString(16).padStart(2,'0')).join('') !== hashes[key])
      throw Error('Berkas model berbeda dari versi eksperimen.');
  }
  sessions[key] = await ort.InferenceSession.create(bytes,{executionProviders:['wasm']});
  return sessions[key];
}
function tensor(rgb, mode) {
  const a = mode==='migan'? new Uint8Array(3*size) : new Float32Array(3*size);
  for(let i=0;i<size;i++) for(let c=0;c<3;c++) {
    const v=rgb[3*i+c];
    a[c*size+i]=mode==='score'?v/127.5-1:mode==='lama'?v/255:v;
  }
  return new ort.Tensor(a,[1,3,N,N]);
}
// SSIM per kanal pada jendela Gaussian 11 × 11, sigma 1,5.
function quality(ref,out,mask,map) {
  const weights=Array.from({length:11},(_,i)=>Math.exp(-((i-5)**2)/4.5));
  const sum=weights.reduce((a,b)=>a+b);
  const reflect=i=>i<0?-1-i:i>=N?2*N-i-1:i;
  let err=0,ssim=0,lpips=0,n=0;
  for(let i=0;i<size;i++) if(mask[i]) {
    n++;lpips+=map[i];
    const x=i%N,y=Math.floor(i/N);
    for(let c=0;c<3;c++){
      err+=(ref[3*i+c]-out[3*i+c])**2;
      let u=0,v=0,aa=0,bb=0,ab=0;
      for(let j=0;j<11;j++){
        const row=N*reflect(y+j-5);
        for(let k=0;k<11;k++){
          const z=3*(row+reflect(x+k-5))+c;
          const a=ref[z],b=out[z],w=weights[j]*weights[k]/(sum*sum);
          u+=w*a;v+=w*b;aa+=w*a*a;bb+=w*b*b;ab+=w*a*b;
        }
      }
      ssim+=(2*u*v+6.5025)*(2*(ab-u*v)+58.5225)/
        ((u*u+v*v+6.5025)*(aa-u*u+bb-v*v+58.5225));
    }
  }
  return {psnr_mask:err?10*Math.log10(255**2*3*n/err):null,ssim_mask:ssim/(3*n),lpips_mask:lpips/n};
}
self.onmessage=async ({data:{rgba,x,y,side,radius}})=>{
  try {
    const cv=await self.cv;
    const mask=new Uint8Array(size),ref=new Uint8Array(size*3);
    for(let i=0;i<size;i++){
      for(let c=0;c<3;c++)ref[i*3+c]=rgba[4*i+c];
      mask[i]=+(i%N>=x && i%N<x+side && i>=y*N && i<(y+side)*N);
    }
    const input=ref.slice();
    for(let i=0;i<size;i++)if(mask[i])input.fill(0,3*i,3*i+3);
    const scorer=await model('score','LPIPS');
    const rows=[];
    for(const [method,label] of [['telea','Telea'],['lama','LaMa'],['migan','MI-GAN']]){
      const session=method==='telea'?null:await model(method,label);
      postMessage({progress:'Memproses '+label+'…'});
      const out=ref.slice(),start=performance.now();
      if(!session){
        const a=cv.matFromArray(N,N,cv.CV_8UC3,input),m=cv.matFromArray(N,N,cv.CV_8UC1,mask),dst=new cv.Mat();
        try{cv.inpaint(a,m,dst,radius,cv.INPAINT_TELEA);out.set(dst.data);}
        finally{a.delete();m.delete();dst.delete();}
      }else{
        const m=method==='lama'?Float32Array.from(mask):mask.map(v=>255*(1-v));
        const res=await session.run({image:tensor(input,method),mask:new ort.Tensor(m,[1,1,N,N])});
        const values=res[session.outputNames[0]].data;
        for(let i=0;i<size;i++)if(mask[i])for(let c=0;c<3;c++){
          const value=values[c*size+i];
          if(!Number.isFinite(value))throw Error('Nilai model tidak valid.');
          out[3*i+c]=Math.max(0,Math.min(255,value));
        }
      }
      const seconds=(performance.now()-start)/1000;
      const {map}=await scorer.run({ref:tensor(ref,'score'),pred:tensor(out,'score')});
      const pixels=rgba.slice();
      for(let i=0;i<size;i++)for(let c=0;c<3;c++)pixels[4*i+c]=out[3*i+c];
      rows.push({method,seconds,pixels,...quality(ref,out,mask,map.data)});
    }
    postMessage({rows});
  }catch(e){console.error(e);postMessage({error:'Uji gagal. Periksa koneksi dan gunakan browser laptop terbaru. '+String(e.message||e).slice(0,120)});}
};
