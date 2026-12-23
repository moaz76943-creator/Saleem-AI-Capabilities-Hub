import time,resource,json
t=time.time()
from faster_whisper import WhisperModel
m=WhisperModel('tiny',device='cpu',compute_type='int8')
print('load+download sec',round(time.time()-t,1))
t=time.time(); segs,info=m.transcribe('sample.wav',language='ar',word_timestamps=True)
segs=list(segs)
print('transcribe sec',round(time.time()-t,2),'lang',info.language,round(info.language_probability,3))
print('segments',[(round(s.start,2),round(s.end,2),s.text) for s in segs])
print('rss_mb',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024))
