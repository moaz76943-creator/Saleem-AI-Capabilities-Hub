import time,resource,wave
import numpy as np
w=wave.open('sample.wav'); audio=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
from faster_whisper import WhisperModel
m=WhisperModel('tiny',device='cpu',compute_type='int8')
t=time.time(); segs,info=m.transcribe(audio,language='ar',word_timestamps=True); segs=list(segs)
print('transcribe sec',round(time.time()-t,2),'segments',[(round(s.start,2),round(s.end,2),s.text) for s in segs])
print('rss_mb',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
