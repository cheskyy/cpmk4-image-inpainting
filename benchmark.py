"""Local smoke test and timing for three inpainting methods on Apple Silicon."""
from time import perf_counter as clock
start = clock()
import argparse, csv
from pathlib import Path
import cv2 as cv
import numpy as np
import onnxruntime as ort
ort.disable_telemetry_events()

root = Path(__file__).resolve().parent
p = argparse.ArgumentParser()
p.add_argument('--image')
p.add_argument('--mask', help='White = hole, black = known')
p.add_argument('--radius', type=float, default=3)
p.add_argument('--runs',type=int,default=5)
p.add_argument('--threads',type=int,default=4)
p.add_argument('--out',default='trial')
a = p.parse_args()
if a.runs<1 or a.radius<=0 or a.threads<1: p.error('Use positive parameters')
out = root/a.out
out.mkdir(exist_ok=True,parents=True)
if a.image:
    bgr=cv.imread(a.image)
    if bgr is None: p.error('Cannot read image')
    rgb=cv.cvtColor(cv.resize(bgr,(512,512)),cv.COLOR_BGR2RGB)
else:
    # Diagnostic pattern only. No personal dataset needed.
    y,x=np.indices((512,512))
    rgb=np.stack([70+x//3,90+y//4,180-x//5],axis=-1).astype('uint8')
    rgb[((x+y//2)%65<3)|(y%65<3)]=225
    cv.line(rgb,(0,420),(511,100),(30,64,90),12)
masks={}
if a.mask:
    m=cv.imread(a.mask,0)
    if m is None: p.error('Cannot read mask')
    masks['custom']=(cv.resize(m,(512,512),interpolation=cv.INTER_NEAREST)>127).astype('uint8')*255
else:
    for percent in (10,25,40):
        side=round(512*np.sqrt(percent/100))
        lo=(512-side)//2
        m=np.zeros((512,512),np.uint8)
        m[lo:lo+side,lo:lo+side]=255
        masks[str(percent)]=m

options=ort.SessionOptions()
options.intra_op_num_threads=a.threads
options.add_session_config_entry('session.intra_op.allow_spinning','0')
sessions={}
for name in ['lama','migan']:
    t=clock()
    s=ort.InferenceSession(str(root/'models'/(name+'.onnx')),options,providers=['CPUExecutionProvider'])
    sessions[name]=s
    print(name,'load',round(clock()-t,3),[(v.name,v.type,v.shape) for v in s.get_inputs()])
print('ready',round(clock()-start,3))

def infer(name,src,m):
    if name=='telea':
        return cv.inpaint(src,m,a.radius,cv.INPAINT_TELEA)
    image=np.ascontiguousarray(src.transpose(2,0,1)[None])
    mask=m[None,None]
    if name=='lama':
        image=image.astype('float32')/255
        mask=mask.astype('float32')/255
    else:
        mask=255-mask
    s=sessions[name]
    result=s.run(None,{k.name:v for k,v in zip(s.get_inputs(),[image,mask])})[0]
    assert np.isfinite(result).all()
    pred=result[0].transpose(1,2,0)
    if name=='lama' and pred.max()<=1.01: pred=pred*255
    return np.where(m[:,:,None]>0,np.clip(pred,0,255).astype('uint8'),src)

rows=[]
for i in range(a.runs+1):
    for label,m in masks.items():
        hole=m>0
        if not hole.any() or hole.all(): p.error('Invalid mask')
        src=rgb.copy()
        src[hole]=0
        frames=[src]
        times=[]
        for name in ['telea','lama','migan']:
            t=clock()
            result=infer(name,src,m)
            times.append(clock()-t)
            assert result.shape==rgb.shape and np.array_equal(result[~hole],rgb[~hole])
            if not a.image: assert result[hole].mean()>5
            frames.append(result)
        if i==0:
            assert cv.imwrite(str(out/f'grid_{label}.png'),cv.cvtColor(np.hstack(frames),cv.COLOR_RGB2BGR))
        rows.append([i,label,*times,sum(times)])
        print(i,label,*[round(t,4) for t in rows[-1][2:]])
        if i==0 and len(rows)==1: print('first grid',round(clock()-start,3))
with (out/'times.csv').open('w') as f:
    w=csv.writer(f)
    w.writerow(['round','mask','telea_s','lama_s','migan_s','total_s'])
    w.writerows(rows)
for label in masks:
    data=np.array([r[2:] for r in rows if r[0] and r[1]==label])
    print(label,'median',np.median(data,0).round(4),'max',data.max(0).round(4))
