"""Read-only diagnostic: detect relatively quiet windows around known scene cuts.
This measures acoustic energy, not word boundaries or pronunciation.
A quiet window is not evidence of an intact word. Human/ASR alignment remains needed.
"""
from pathlib import Path
import argparse, json, math, subprocess
import numpy as np
SR=16000
def inspect(path, cuts, threshold=-38, pre_ms=180, post_ms=40):
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(Path(path)),'-map','0:a:0','-ac','1','-ar',str(SR),'-f','f32le','-'])
    signal=np.frombuffer(raw,dtype='<f4')
    if signal.size==0:raise ValueError('empty audio')
    bins=160
    p=signal[:signal.size//bins*bins].reshape(-1,bins)
    db=20*np.log10(np.maximum(np.sqrt(np.mean(p*p,axis=1)),1e-12))
    quiet=db<threshold
    out=[]
    for t in cuts:
        k=round(t*100);i=k-1
        if not 1<=k<len(quiet):
            out.append({'cut_s':t,'status':'outside_audio'});continue
        while i>=0 and quiet[i]:i-=1
        before=(k-i-1)*10
        j=k
        while j<len(quiet) and quiet[j]:j+=1
        after=(j-k)*10
        out.append({'cut_s':t,'quiet_before_ms':before,'quiet_after_ms':after,'energy_gate':bool(before>=pre_ms and after>=post_ms),'word_clearance':'UNKNOWN'})
    return {'source_seconds':round(signal.size/SR,3),'threshold_dbfs':threshold,'window_ms':10,'pre_ms':pre_ms,'post_ms':post_ms,'cuts':out,'note':'Amplitude heuristic only, not phonetic alignment.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('path');p.add_argument('cuts',nargs='+',type=float);a=p.parse_args();print(json.dumps(inspect(a.path,a.cuts),indent=2))
