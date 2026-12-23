#!/usr/bin/env python3
"""Reels critique+repair: measured defects -> executable repairs.
Usage: python3 scripts/reels_critique.py video.mp4 [--json]
Checks: duration/res/fps, freeze segments, silence, scene changes, loudness.
No audience claim: retention needs platform data; this finds fixable defects."""
import argparse, json, re, subprocess, sys
def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)
def probe(path):
    r=run(["ffprobe","-v","error","-select_streams","v:0","-show_entries",
           "stream=width,height,r_frame_rate:format=duration","-of","json",path])
    d=json.loads(r.stdout or "{}"); s=(d.get("streams") or [{}])[0]
    fps=0
    if "/" in str(s.get("r_frame_rate","")):
        a,b=s["r_frame_rate"].split("/"); fps=round(int(a)/max(int(b),1),2)
    return {"width":s.get("width"),"height":s.get("height"),"fps":fps,
            "duration_s":round(float(d.get("format",{}).get("duration",0)),2)}
def ahash_semantic_changes(path, step_s=0.5, window_s=2.0, threshold=12):
    """Meaning-change detector (2026-12-23): ffmpeg scene>0.35 missed a real
    dry cut (score 0.175) and every gradual xfade (<0.05). Sample 8x8 aHash
    every step_s; an event = Hamming distance >=threshold vs window_s ago
    (catches gradual transitions), deduped to >=1.5s apart. Pure ffmpeg +
    stdlib, CPU-trivial. Returns (event_times, max_distance)."""
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-vf",
        f"fps={1/step_s},scale=8:8,format=gray","-f","rawvideo","-"],
        capture_output=True)
    frames=[r.stdout[i:i+64] for i in range(0,len(r.stdout)-63,64)]
    hashes=[]; means=[]
    for f in frames:
        mean=sum(f)/64; means.append(mean)
        hashes.append(sum((1<<i) for i,b in enumerate(f) if b>mean))
    lag=max(1,int(window_s/step_s)); events=[]; maxd=0
    for i in range(lag,len(hashes)):
        # mean-hash is blind to uniform colour change; add capped mean term
        d=bin(hashes[i]^hashes[i-lag]).count("1")+min(16,int(abs(means[i]-means[i-lag])/8))
        maxd=max(maxd,d)
        if d>=threshold and (not events or i*step_s-events[-1]>=1.5):
            events.append(round(i*step_s,2))
    return events,maxd
def critique(path):
    m=probe(path); defects=[]
    if not m["duration_s"] or not m["width"]:
        # Found 2026-12-23: a missing file scored 100 with zero defects.
        m.update({"freeze_starts_s":[],"silences_over_0.22s":0,"silence_total_s":0,
                  "scene_changes_s":[],"semantic_changes_s":[],"ahash_max_distance_2s":0,
                  "loudness_lufs":None,"score_proxy":0,
                  "defects":[{"defect":"unreadable or missing input (no video stream/duration)",
                              "repair":"fix the path/render first; never trust a score for an unprobed file"}]})
        return m
    if m["duration_s"] and m["duration_s"]<25: defects.append(("duration<25s (sample/proxy only)","extend to 30-40s for production"))
    if m["width"] and m["height"] and m["width"]>=m["height"]: defects.append(("not vertical","render 1080x1920"))
    r=run(["ffmpeg","-i",path,"-vf","freezedetect=n=-60dB:d=1.5","-f","null","-"])
    freezes=re.findall(r"freeze_start: ([\d.]+)",r.stderr)
    m["freeze_starts_s"]=[float(x) for x in freezes]
    if freezes: defects.append((f"freeze/static from {freezes[0]}s","semantic scene change every ~2s: transform/reveal/zoom, not background particles"))
    r=run(["ffmpeg","-i",path,"-af","silencedetect=n=-45dB:d=0.22","-f","null","-"])
    sils=re.findall(r"silence_duration: ([\d.]+)",r.stderr)
    m["silences_over_0.22s"]=len(sils); m["silence_total_s"]=round(sum(map(float,sils)),2)
    if sils: defects.append((f"{len(sils)} silences >0.22s ({m['silence_total_s']}s)","auto-editor/ffmpeg silenceremove with margin, verify sentence joins by ear"))
    r=run(["ffmpeg","-i",path,"-vf","select='gt(scene,0.35)',showinfo","-f","null","-"])
    times=[float(x) for x in re.findall(r"pts_time:([\d.]+)",r.stderr)]
    m["scene_changes_s"]=times
    sem,maxd=ahash_semantic_changes(path)
    m["semantic_changes_s"]=sem; m["ahash_max_distance_2s"]=maxd
    if m["duration_s"]>=6 and len(sem)<max(1,int(m["duration_s"]//4)):
        defects.append(("too few semantic scene changes","new layer/transform every 2-2.5s tied to spoken word"))
    r=run(["ffmpeg","-i",path,"-af","loudnorm=print_format=json","-f","null","-"])
    mm=re.search(r'"input_i"\s*:\s*"(-?[\d.]+)"',r.stderr)
    m["loudness_lufs"]=float(mm.group(1)) if mm else None
    if m["loudness_lufs"] is not None and abs(m["loudness_lufs"]+14)>1.5:
        defects.append((f"loudness {m['loudness_lufs']} LUFS != -14","ffmpeg-normalize to -14 LUFS, TP -1.5"))
    m["defects"]=[{"defect":d,"repair":r} for d,r in defects]
    m["score_proxy"]=max(0,100-15*len(defects)-5*len(freezes))
    return m
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("video"); a=ap.parse_args()
    print(json.dumps(critique(a.video),ensure_ascii=False,indent=1))
