import time, resource, wave, json
import numpy as np
out={}
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
# sample wav
w=wave.open('sample.wav'); n=w.getnframes(); sr=w.getframerate()
audio=np.frombuffer(w.readframes(n),dtype=np.int16).astype(np.float32)/32768
print('sample',sr,len(audio)/sr)
# Silero VAD ONNX
t=time.time()
import onnxruntime as ort
sess=ort.InferenceSession('silero_vad.onnx',providers=['CPUExecutionProvider'])
state=np.zeros((2,1,128),dtype=np.float32); probs=[]
ctx=np.zeros(64,dtype=np.float32)
for i in range(0,len(audio)-512,512):
 chunk=np.concatenate([ctx,audio[i:i+512]])[None,:].astype(np.float32)
 p,state=sess.run(None,{'input':chunk,'state':state,'sr':np.array(sr,dtype=np.int64)})
 probs.append(float(p[0][0])); ctx=audio[i+512-64:i+512]
out['silero']={'sec':round(time.time()-t,2),'max_prob':round(max(probs),3),'mean_prob':round(float(np.mean(probs)),3),'rss_mb':rss()}
print(out['silero'])
# librosa
t=time.time(); import librosa
y,sr2=librosa.load('sample.wav',sr=16000)
rms=librosa.feature.rms(y=y)[0]; tempo=librosa.feature.tempo(y=y,sr=sr2)
out['librosa']={'sec':round(time.time()-t,2),'rms_max':round(float(rms.max()),3),'tempo':[round(float(x),1) for x in np.atleast_1d(tempo)],'rss_mb':rss()}
print(out['librosa'])
# RapidOCR
from PIL import Image,ImageDraw,ImageFont
img=Image.new('RGB',(900,220),'white'); d=ImageDraw.Draw(img)
try: f=ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf',64)
except: f=ImageFont.load_default()
d.text((30,30),'لماذا يطفو الزيت؟',fill='black',font=f)
d.text((30,120),'WHY OIL FLOATS 123',fill='black',font=f)
img.save('ocr.png')
t=time.time()
from rapidocr_onnxruntime import RapidOCR
eng=RapidOCR(); res,_=eng('ocr.png')
out['rapidocr']={'sec':round(time.time()-t,2),'result':[r[1] for r in res] if res else [],'rss_mb':rss()}
print(out['rapidocr'])
json.dump(out,open('results-part1.json','w'),ensure_ascii=False,indent=1)
