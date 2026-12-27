#!/usr/bin/env python3
"""Reels critique+repair: measured defects -> executable repairs.
Usage: python3 scripts/reels_critique.py video.mp4 [--json]
Checks: duration/res/fps, freeze segments, silence, scene changes, loudness.
No audience claim: retention needs platform data; this finds fixable defects."""
import argparse, array, json, math, re, statistics, subprocess, sys
def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)
def probe(path):
    r=run(["ffprobe","-v","error","-show_entries",
           "stream=codec_type,width,height,r_frame_rate,duration,channels,start_time,sample_rate:format=duration","-of","json",path])
    d=json.loads(r.stdout or "{}")
    streams=d.get("streams") or []
    s=next((x for x in streams if x.get("codec_type")=="video"),{})
    fps=0
    if "/" in str(s.get("r_frame_rate","")):
        a,b=s["r_frame_rate"].split("/"); fps=round(int(a)/max(int(b),1),2)
    a=next((x for x in streams if x.get("codec_type")=="audio"),{})
    def _dur(x):
        try: return round(float(x.get("duration")),2)
        except (TypeError,ValueError): return None
    def _start(x):
        try: return round(float(x.get("start_time")),3)
        except (TypeError,ValueError): return None
    return {"width":s.get("width"),"height":s.get("height"),"fps":fps,
            "video_duration_s":_dur(s),"audio_duration_s":_dur(a),
            "video_start_s":_start(s),"audio_start_s":_start(a),
            "audio_channels":a.get("channels"),
            "audio_sample_rate":int(a["sample_rate"]) if str(a.get("sample_rate","")).isdigit() else None,
            "has_audio":any(x.get("codec_type")=="audio" for x in streams),
            "duration_s":round(float(d.get("format",{}).get("duration",0)),2)}
def _sample_hashes(path, step_s=0.5):
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-vf",
        f"fps={1/step_s},scale=8:8,format=gray","-f","rawvideo","-"],
        capture_output=True)
    frames=[r.stdout[i:i+64] for i in range(0,len(r.stdout)-63,64)]
    hashes=[]; means=[]
    for f in frames:
        mean=sum(f)/64; means.append(mean)
        hashes.append(sum((1<<i) for i,b in enumerate(f) if b>mean))
    return hashes,means
def _dist(h1,m1,h2,m2):
    # mean-hash is blind to uniform colour change; add capped mean term
    return bin(h1^h2).count("1")+min(16,int(abs(m1-m2)/8))
def hook_motion(path, step_s=0.5):
    """Visual change inside the first 2s (hook window). Semantic events lag
    by the 2s comparison window, so the hook needs its own 0->1s/0->2s
    distance. Returns max distance; <6 = effectively static hook."""
    hashes,means=_sample_hashes(path,step_s)
    if len(hashes)<3: return 0
    return max(_dist(hashes[0],means[0],hashes[i],means[i])
               for i in (int(1/step_s),min(len(hashes)-1,int(2/step_s))))
def dead_zones(semantic_changes_s, duration_s, max_gap_s=3.5):
    """Longest stretches with no meaning change = predicted exit zones.
    Event times lag the real change by up to the 2s window; treat zone
    bounds as approximate and repair at the midpoint."""
    points=[0.0]+list(semantic_changes_s)+[float(duration_s)]
    return [{"from_s":round(a,2),"to_s":round(b,2),"gap_s":round(b-a,2)}
            for a,b in zip(points,points[1:]) if b-a>max_gap_s]
def ahash_semantic_changes(path, step_s=0.5, window_s=2.0, threshold=12):
    """Meaning-change detector (2026-12-23): ffmpeg scene>0.35 missed a real
    dry cut (score 0.175) and every gradual xfade (<0.05). Sample 8x8 aHash
    every step_s; an event = Hamming distance >=threshold vs window_s ago
    (catches gradual transitions), deduped to >=1.5s apart. Pure ffmpeg +
    stdlib, CPU-trivial. Returns (event_times, max_distance)."""
    hashes,means=_sample_hashes(path,step_s)
    lag=max(1,int(window_s/step_s)); events=[]; maxd=0
    for i in range(lag,len(hashes)):
        d=_dist(hashes[i],means[i],hashes[i-lag],means[i-lag])
        maxd=max(maxd,d)
        if d>=threshold and (not events or i*step_s-events[-1]>=1.5):
            events.append(round(i*step_s,2))
    return events,maxd
def _norm_words(text):
    return re.findall(r"[a-z0-9']+",(text or "").lower())
def caption_words_match(expected,ocr_text):
    """Pure matcher: burned caption must read back as the script words,
    in order. Catches merged words ('Honeynever') and wrong words that
    every pixel/audio check passes. Returns (ok, expected, got)."""
    exp,got=_norm_words(expected),_norm_words(ocr_text)
    return exp==got,exp,got
def caption_ocr(path,at_s,tessdata=None,lang="eng"):
    """OCR the caption band (y 49%-65% of height, our caption zone) of one
    frame via Tesseract (tesserocr). Measured 2026-12-25: gray+threshold
    crop read 7/7 planted frames exactly (clean/merged/wrong/karaoke/
    small/low-contrast/hook, ~0.13s) while 2x-upscaled crop read 3/7.
    Returns text, or None when OCR is unavailable (caller must defect,
    never silently pass)."""
    try:
        import tesserocr
    except ImportError:
        return None
    import os,tempfile
    with tempfile.TemporaryDirectory() as d:
        png=os.path.join(d,"cap.png")
        r=run(["ffmpeg","-v","error","-ss",str(at_s),"-i",path,"-frames:v","1",
               "-vf","crop=iw:ih*0.16:0:ih*0.49,format=gray,"
                     "lut=y='if(gt(val,170),255,0)'","-y",png])
        if r.returncode or not os.path.exists(png): return None
        try:
            with tesserocr.PyTessBaseAPI(path=tessdata,lang=lang) as api:
                api.SetImageFile(png)
                return api.GetUTF8Text().strip()
        except Exception:
            return None
def first_frame_std(path):
    """Spatial std of frame 0 at 54x96 gray. Solid colour cards measure
    <=0.1; textured/real frames >=4.5 (measured 2026-12-25). 8x8 std
    is useless here: heavy noise averages down to 1.9 at that size."""
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-frames:v","1",
        "-vf","scale=54:96,format=gray","-f","rawvideo","-"],capture_output=True)
    px=r.stdout
    if len(px)<100: return None
    mu=sum(px)/len(px)
    return round((sum((b-mu)**2 for b in px)/len(px))**0.5,2)
def segment_loudness_jumps(path):
    """Sustained per-segment loudness jump (2026-12-25): integrated LUFS
    and true peak can both pass while one sentence/scene take sits far
    below or above the rest (mixed TTS takes, one gain error) -- the
    viewer hears a quiet/loud sentence no gate caught. RMS in 2s
    windows (1s hop); reference = median of clearly-voiced windows;
    evaluate every non-silence window (evaluating only voiced windows
    would exclude the quiet segment itself, its voiced fraction
    collapses). Defect = 2 consecutive windows both beyond +-5 dB on
    the same side. Calibrated on 6 real Reels: worst single-window
    deviation -4.86 dB, zero sustained pairs; planted -9 dB/6s segment
    (integrated -14.64 LUFS, TP -1.09, both clean) deviates -8.2..-10.4
    dB across 4 pairs. Returns [{t, dev_db:[a,b]}]."""
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-vn","-ac","1",
                      "-ar","16000","-f","s16le","-"],capture_output=True)
    if r.returncode or len(r.stdout)<2*16000*2: return []
    x=array.array("h"); x.frombytes(r.stdout[:len(r.stdout)//2*2])
    win,hop=2*16000,16000; ws=[]
    for s in range(0,len(x)-win+1,hop):
        w=x[s:s+win]
        rms=math.sqrt(sum(v*v for v in w)/win)/32768.0
        db=20*math.log10(rms+1e-9)
        voiced=sum(1 for v in w if abs(v)>328)/win  # > -40 dBFS
        ws.append((s/16000,db,voiced))
    ref=[db for _,db,v in ws if db>-45 and v>0.25]
    if len(ref)<5: return []
    med=statistics.median(ref)
    active=[(t,db-med) for t,db,v in ws if db>med-20 and v>0.02]
    jumps=[]
    for (ta,da),(tb,db) in zip(active,active[1:]):
        if tb-ta==1.0 and ((da<=-5 and db<=-5) or (da>=5 and db>=5)):
            jumps.append({"t":ta,"dev_db":[round(da,2),round(db,2)]})
    return jumps
def silence_verdict(segments,duration_s,has_audio,loudness_lufs):
    """Silent-track + late-voice verdict from silencedetect segments
    [(start,end),...]. Measured 2026-12-26 on honey-golden-v2 (85):
    replacing its audio with a silent track still scored 85 (one long
    silence = one defect, loudness None = no defect), and delaying the
    voice 2s also scored 85 (leading silence was never distinguished
    from mid-sentence pauses). A present-but-silent track is the same
    viewer defect as no audio stream (cap 20); voice starting after
    1.0s wastes half the 0-2s hook window (cap 40). Pure for testing."""
    total=sum(max(0.0,e-s) for s,e in segments)
    leading=segments[0][1] if segments and segments[0][0]<=0.05 else 0.0
    # Trailing silence (2026-12-26): muting the last 3.0s of
    # honey-golden-v2 (voice ends, scenes keep moving in silence)
    # scored 85 = the clean original -- gated loudness ignores the
    # tail and the extra silence only raised a count inside an
    # existing generic defect. A safe loop tail is ~0.3-0.5s; >1.0s
    # of dead air at the loop point is the mirror of late voice.
    trailing=(segments[-1][1]-segments[-1][0]
              if segments and duration_s
              and segments[-1][1]>=duration_s-0.10 else 0.0)
    ratio=(total/duration_s) if duration_s else 0.0
    defects=[]; caps=[]
    if has_audio and duration_s and (loudness_lufs is None or ratio>=0.90):
        defects.append((f"silent/near-silent audio track ({total:.1f}s of "
            f"{duration_s:.1f}s silence, loudness {loudness_lufs})",
            "mux the real voice track and re-critique; a silent track "
            "with a stream present is still a silent Reel"))
        caps.append(("silent/near-silent audio track",20))
    else:
        if has_audio and leading>1.0:
            defects.append((f"voice starts late: {leading:.2f}s leading silence",
                "trim leading silence so the hook word lands inside 0-1s, "
                "then re-critique"))
            caps.append(("voice starts after 1s",40))
        if has_audio and trailing>1.0:
            defects.append((f"voice ends early: {trailing:.2f}s trailing "
                "silence at the loop point",
                "trim the dead tail to a safe ~0.3-0.5s loop tail or "
                "extend voice/SFX to the end, then re-critique"))
            caps.append(("trailing silence over 1s",40))
    return {"leading_silence_s":round(leading,2),
            "trailing_silence_s":round(trailing,2),
            "silence_ratio":round(ratio,3),"defects":defects,"caps":caps}
def repeated_shot_verdict(hashes,means,step_s=0.5):
    """Repeated-shot verdict from 0.5s sample hashes. Measured
    2026-12-26: replacing 12-17s of honey-golden-v2 (85) with a copy
    of its own 2-7s scored 85 = clean -- every cut still counted as a
    semantic change, so dead-zone/semantic checks passed a Reel that
    shows the viewer the same 5s twice. A repeat = >=4 consecutive
    samples (2s) matching samples >=4s earlier at distance <=6, with
    real variation inside the segment (a static scene matching itself
    stays owned by freeze/dead-zone). Clean v2 longest such run <3
    samples; planted run 10 samples at distance 0. Pure for testing."""
    repeats=[]
    n=len(hashes); min_off=max(1,int(4.0/step_s))
    for off in range(min_off,n):
        run=0
        for i in range(off,n+1):
            match=(i<n and _dist(hashes[i],means[i],
                                 hashes[i-off],means[i-off])<=6)
            if match:
                run+=1; continue
            if run>=4:
                seg=list(range(i-run-off,i-off))
                variation=max((_dist(hashes[j],means[j],
                                     hashes[seg[0]],means[seg[0]])
                               for j in seg),default=0)
                if variation>6:
                    repeats.append({
                        "first_at_s":round(seg[0]*step_s,2),
                        "repeat_at_s":round((i-run)*step_s,2),
                        "length_s":round(run*step_s,2)})
            run=0
    # neighbouring offsets describe the same repeat; keep the longest
    repeats.sort(key=lambda r:-r["length_s"])
    kept=[]
    for r in repeats:
        if not any(abs(r["repeat_at_s"]-k["repeat_at_s"])<=1.0
                   for k in kept):
            kept.append(r)
    defects=[]; caps=[]
    if kept:
        r=kept[0]
        defects.append((f"repeated shot: {r['length_s']}s at "
            f"{r['repeat_at_s']}s repeats the shot at {r['first_at_s']}s",
            "replace the repeat with a new meaning change tied to the "
            "spoken word; a recycled shot is a predicted exit, then "
            "re-critique"))
        caps.append(("repeated shot",40))
    return {"repeats":kept,"defects":defects,"caps":caps}
def black_segment_verdict(means,step_s=0.5):
    """Mid-Reel black segment verdict from 0.5s sample means. Measured
    2026-12-26: 3.0s of black spliced at 10s into honey-golden-v2 (85)
    scored 65 with no cap -- only a generic freeze defect, so simulate
    could rank a black-holed variant above a clean one with several
    minor defects. A run of >=4 samples (2s) with mean <12 (the
    first-frame black threshold) caps at 40, mirroring repeated-shot.
    A run starting at sample 0 stays owned by the first-frame cap (20).
    Pure for testing."""
    segments=[]; run=0
    for i in range(len(means)+1):
        if i<len(means) and means[i]<12:
            run+=1; continue
        if run>=4 and i-run>0:
            segments.append({"from_s":round((i-run)*step_s,2),
                             "length_s":round(run*step_s,2)})
        run=0
    defects=[]; caps=[]
    if segments:
        s=segments[0]
        defects.append((f"black segment: {s['length_s']}s of black from "
            f"{s['from_s']}s (viewer sees a dead screen mid-Reel)",
            "replace the black hole with the scene it replaced or cut it; "
            "a fade through black over 2s is an exit point, then re-critique"))
        caps.append(("black segment",40))
    return {"segments":segments,"defects":defects,"caps":caps}
def white_segment_verdict(means,step_s=0.5):
    """Mid-Reel white segment verdict, mirror of black_segment_verdict.
    Measured 2026-12-26: 3.0s of white spliced at 10s into
    honey-golden-v2 (85) scored 65 with no cap -- only a generic
    freeze defect, exactly the black hole's pre-fix score. A run of
    >=4 samples (2s) with mean >243 caps at 40; a run starting at
    sample 0 stays owned by the uniform-first-frame cap (20). Clean
    v2 max sample mean 98.9, planted run 255. Pure for testing."""
    segments=[]; run=0
    for i in range(len(means)+1):
        if i<len(means) and means[i]>243:
            run+=1; continue
        if run>=4 and i-run>0:
            segments.append({"from_s":round((i-run)*step_s,2),
                             "length_s":round(run*step_s,2)})
        run=0
    defects=[]; caps=[]
    if segments:
        s=segments[0]
        defects.append((f"white segment: {s['length_s']}s of white from "
            f"{s['from_s']}s (viewer sees a blank flash-card mid-Reel)",
            "replace the white hole with the scene it replaced or cut it; "
            "a fade through white over 2s is an exit point, then re-critique"))
        caps.append(("white segment",40))
    return {"segments":segments,"defects":defects,"caps":caps}
def freeze_segment_verdict(segments):
    """Mid-Reel frozen-frame verdict from freezedetect (start,duration)
    pairs. Measured 2026-12-26: 3.0s of a held textured frame spliced
    at 10s into honey-golden-v2 (85) scored 65 with no cap -- the same
    uncapped hole black/white segments had, but with a real picture,
    so neither colour verdict fires and only a generic freeze defect
    (-20) applied. A freeze >=2.0s starting after the hook caps at
    40, mirroring black/white/repeated-shot; a freeze from ~0s stays
    owned by the freeze-from-0 cap (20) and holds under 2s (a beat
    pause) pass. Pure for testing."""
    segs=[{"from_s":round(a,2),"length_s":round(d,2)}
          for a,d in segments if a>=0.5 and d>=2.0]
    defects=[]; caps=[]
    if segs:
        s0=segs[0]
        defects.append((f"frozen segment: {s0['length_s']}s held frame from "
            f"{s0['from_s']}s (viewer sees a still photo mid-Reel)",
            "animate or replace the held frame with a meaning change tied "
            "to the spoken word; a still photo is a predicted exit, then "
            "re-critique"))
        caps.append(("frozen segment",40))
    return {"segments":segs,"defects":defects,"caps":caps}

def loudness_verdict(loudness_lufs):
    """Integrated-loudness verdict. Measured 2026-12-26: honey-golden-v2
    attenuated -16dB (-30.54 LUFS, voice barely audible) scored 70 with
    no cap -- only the generic loudness defect (-15) plus extra silence
    defects, so simulate could rank a near-inaudible variant above a
    clean one with several minor defects. Deviation >1.5 LU from -14 is
    the existing defect; deviation >6 LU (viewer reaches for volume or
    exits) caps at 40, mirroring black/white/freeze segments. None
    (no audio) stays owned by the no-audio cap. Pure for testing."""
    defects=[]; caps=[]
    if loudness_lufs is not None and abs(loudness_lufs+14)>1.5:
        defects.append((f"loudness {loudness_lufs} LUFS != -14",
                        "ffmpeg-normalize to -14 LUFS, TP -1.5"))
        if abs(loudness_lufs+14)>6:
            caps.append(("loudness far from -14 LUFS",40))
    return {"defects":defects,"caps":caps}

def stream_duration_verdict(video_duration_s,audio_duration_s,has_audio):
    """Audio/video stream-length verdict. Measured 2026-12-26:
    honey-golden-v2 (85) with its audio stream truncated at 20.0s of
    25.8s scored 85 = clean -- silencedetect sees no trailing segment
    because the stream simply ends, so the trailing-silence verdict
    never fires and the last scenes play mute. A stream ending >1.0s
    before the other caps at 40 (mirror of trailing silence); small
    container/priming differences and unknown durations pass. Pure."""
    defects=[]; caps=[]
    if has_audio and video_duration_s and audio_duration_s:
        gap=round(video_duration_s-audio_duration_s,2)
        if gap>1.0:
            defects.append((f"audio stream ends {gap}s before the video "
                f"({audio_duration_s}s vs {video_duration_s}s; last scenes play mute)",
                "re-mux the full voice track to the video length, then re-critique"))
            caps.append(("audio stream shorter than video",40))
        elif gap<-1.0:
            defects.append((f"audio stream runs {-gap}s past the video "
                f"({audio_duration_s}s vs {video_duration_s}s; voice is cut at the loop)",
                "trim/extend so voice and video end together with a safe loop tail, then re-critique"))
            caps.append(("audio stream longer than video",40))
    return {"defects":defects,"caps":caps}

def av_sync_verdict(video_start_s,audio_start_s,has_audio):
    """A/V start-offset verdict. Measured 2026-12-26: honey-golden-v2
    (85) re-muxed with audio start_time +0.589s scored 85 = clean --
    durations match, loudness matches, silencedetect timestamps shift
    with the stream, so voice runs 0.6s behind every caption/scene
    change and the loop tail is clipped. |offset| >0.25s caps at 40;
    AAC priming/container offsets (~0.02s) and unknown starts pass.
    Pure for testing."""
    defects=[]; caps=[]
    if has_audio and video_start_s is not None and audio_start_s is not None:
        off=round(audio_start_s-video_start_s,3)
        if abs(off)>0.25:
            side="behind" if off>0 else "ahead of"
            defects.append((f"audio starts {abs(off)}s {side} the video "
                f"(voice out of sync with captions/scenes)",
                "re-mux with aligned start times (aresample=async=1 / -shortest off, check itsoffset), then re-critique"))
            caps.append(("audio/video out of sync",40))
    return {"defects":defects,"caps":caps}

def sample_rate_verdict(sample_rate,has_audio):
    """Audio sample-rate verdict. Measured 2026-12-26: honey-golden-v2
    (85, 96kHz) resampled to 8kHz telephone audio scored 85 = clean --
    probe never read sample_rate, loudness/silence/channel checks all
    hear the muffled voice fine, but consonants above 4kHz are gone and
    the viewer hears a phone call. Floor 22050Hz caps at 40: Kokoro's
    native 24kHz passes, 16kHz/8kHz do not; unknown/no-audio pass
    (no-audio has its own cap). Pure for testing."""
    defects=[]; caps=[]
    if has_audio and sample_rate and sample_rate<22050:
        defects.append((f"low audio sample rate {sample_rate}Hz (<22050 floor; muffled telephone voice)",
            "re-export audio at 48kHz from the source voice; upsampling an 8/16kHz file does not restore consonants"))
        caps.append(("low audio sample rate",40))
    return {"defects":defects,"caps":caps}

def blur_verdict(blur_values):
    """Soft/over-compressed verdict. Measured 2026-12-27: honey-golden-v2
    re-encoded CRF45 (0.26Mbps) scored 85 = the 3.28Mbps clean original --
    critique never measured sharpness, and blockdetect stayed blind on
    this flat content (1.27 clean vs 2.21 CRF45, defect line >40), while
    blurdetect separated cleanly (median 5.65, 10% frames >7 clean;
    5.52/0% v6, 5.54/0% v7; CRF45 median 7.97, 88% >7). Same line as
    frame_guard: median >7 or >30% sampled frames >7 caps at 40.
    No values (unreadable) pass here; missing input has its own cap.
    Pure for testing."""
    defects=[]; caps=[]
    finite=[b for b in (blur_values or []) if b==b and abs(b)!=float("inf")]
    if finite:
        med=statistics.median(finite)
        soft=sum(1 for b in finite if b>7)/len(finite)
        if med>7 or soft>0.30:
            defects.append((f"soft/over-compressed frames (blurdetect median {med:.2f}, {soft:.0%} >7; sharp honey reads 5.5-5.7)",
                "re-encode from source at sane CRF/bitrate (master >=1.3Mbps at 1080x1920); upscaling/sharpening a CRF45 file does not restore detail"))
            caps.append(("soft/over-compressed frames",40))
    return {"defects":defects,"caps":caps}

def blur_values(path,fps=2):
    """blurdetect at native resolution (scale-dependent; never downscale)."""
    r=subprocess.run(["ffmpeg","-v","info","-i",path,"-vf",
        f"fps={fps},blurdetect,metadata=print","-an","-f","null","-"],
        capture_output=True,text=True)
    out=[]
    for line in r.stderr.splitlines():
        if "lavfi.blur=" in line:
            try: out.append(float(line.rsplit("=",1)[-1]))
            except ValueError: pass
    return out

def saturation_verdict(sat_values):
    """Monochrome/desaturated verdict. Measured 2026-12-27: honey-golden-v2
    (85) re-encoded hue=s=0 keeps identical luma, so every mean/hash/blur/
    audio check passes while the colour that carries the hook (golden
    honey) is gone -- signalstats SATAVG median 0.0 planted vs 33.4 clean
    v2, 24.1 v6, 19.4 v7 (fps=2, 270x480). Median <3 caps at 40: only a
    near-total desaturation fires, muted-but-colour scenes pass. No
    values pass here; missing input has its own cap. Pure for testing."""
    defects=[]; caps=[]
    finite=[b for b in (sat_values or []) if b==b and abs(b)!=float("inf")]
    if finite:
        med=statistics.median(finite)
        if med<3:
            defects.append((f"monochrome/desaturated frames (SATAVG median {med:.1f}; colour honey reads 19-33)",
                "re-export in colour from source; check hue/saturation filters and colour-space conversion in the render chain"))
            caps.append(("monochrome/desaturated frames",40))
    return {"defects":defects,"caps":caps}

def saturation_values(path,fps=2):
    """signalstats SATAVG at fps=2, 270x480 (calibration scale above)."""
    r=subprocess.run(["ffmpeg","-v","info","-i",path,"-vf",
        f"fps={fps},scale=270:480,signalstats,"
        "metadata=print:key=lavfi.signalstats.SATAVG",
        "-an","-f","null","-"],capture_output=True,text=True)
    out=[]
    for line in r.stderr.splitlines():
        if "SATAVG=" in line:
            try: out.append(float(line.rsplit("=",1)[-1]))
            except ValueError: pass
    return out

def channel_stats(path):
    """Per-channel RMS (dBFS) + L/R correlation from one stereo decode
    at 16kHz. Returns (rms_db list, correlation or None)."""
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-vn","-ac","2",
                      "-ar","16000","-f","s16le","-"],capture_output=True)
    if r.returncode or len(r.stdout)<4: return [],None
    x=array.array("h"); x.frombytes(r.stdout[:len(r.stdout)//4*4])
    left,right=x[0::2],x[1::2]
    def _rms_db(ch):
        ms=sum(v*v for v in ch)/max(len(ch),1)
        return round(10*math.log10(ms/32768.0**2),2) if ms else None
    rms=[_rms_db(left),_rms_db(right)]
    denom=math.sqrt(sum(v*v for v in left)*sum(v*v for v in right))
    corr=(round(sum(a*b for a,b in zip(left,right))/denom,3)
          if denom else None)
    return rms,corr

def channel_verdict(rms_db,correlation,channels):
    """Dead-channel / out-of-phase verdict. Measured 2026-12-26:
    honey-golden-v2 (85, mono) re-muxed left-only stereo (R=-inf,
    L=-14.6 dBFS RMS) scored 85 = clean, loudness -14.5 LUFS --
    silencedetect/loudnorm/segment checks all hear the live channel,
    so a viewer on the dead earbud hears nothing and no gate fired.
    A channel >20dB below its voiced partner (or silent) caps at 40;
    correlation <-0.5 (channels inverted, mono phone speaker cancels
    the voice) caps at 40. Mono and balanced stereo pass. Pure."""
    defects=[]; caps=[]
    if channels and channels>=2 and len(rms_db)==2:
        live=[v for v in rms_db if v is not None]
        if live and max(live)>-45:
            dead=[i for i,v in enumerate(rms_db)
                  if v is None or v<max(live)-20]
            if dead:
                side="left" if dead[0]==0 else "right"
                defects.append((f"dead {side} audio channel "
                    f"(channel RMS {rms_db} dBFS; one earbud hears nothing)",
                    "re-mux voice to both channels (dual-mono or true stereo), then re-critique"))
                caps.append(("dead audio channel",40))
        if correlation is not None and correlation<-0.5:
            defects.append((f"audio channels out of phase "
                f"(correlation {correlation}; mono playback cancels the voice)",
                "fix channel polarity/pan in the mux, then re-critique"))
            caps.append(("audio out of phase",40))
    return {"defects":defects,"caps":caps}

def stepped_from_diffs(diffs,fps=30.0):
    """Stepped-animation verdict from per-frame mean-abs diffs (ported
    from templates/animation/step_guard.py, 2026-12-25: the guard existed
    standalone but critique never called it, so a 6fps-effective clip in
    a 30fps container scored identically to its smooth twin, 55=55).
    Defect = >=8 hold-jump cycles, >=40% coverage, median hold >=3
    frames (effective <=7.5fps). Animation on twos (hold 1) and static
    scenes (other guards own those) pass. Pure function for testing."""
    if not diffs: return {"defects":[],"cycles":0,"coverage":0,
                          "median_hold_frames":0,"effective_fps":None}
    scale=sorted(diffs)[min(len(diffs)-1,int(0.95*len(diffs)))]
    held,jump=0.20*scale,0.60*scale
    runs,run=[],0
    for d in diffs if scale>=0.05 else []:
        if d<=held: run+=1
        elif d>=jump:
            if run: runs.append(run)
            run=0
        else: run=0
    stepped=[r for r in runs if r>=2]
    cycles=len(stepped)
    coverage=(sum(r+1 for r in stepped)/len(diffs)) if diffs else 0
    median_hold=statistics.median(stepped) if stepped else 0
    eff=round(fps/(median_hold+1),1) if median_hold else None
    defects=[]
    if cycles>=8 and coverage>=0.40 and median_hold>=3:
        defects.append(f"stepped animation: {cycles} hold-jump cycles, "
            f"median hold {median_hold:g} frames = effective {eff} fps "
            f"in a {fps:g} fps container over {coverage:.0%} of the clip")
    return {"defects":defects,"cycles":cycles,"coverage":round(coverage,3),
            "median_hold_frames":median_hold,"effective_fps":eff}
def stepped_animation(path,fps):
    fps=min(30.0,fps or 30.0)
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-vf",
        f"fps={fps:g},scale=54:96,format=gray","-f","rawvideo","-"],
        capture_output=True)
    size=54*96
    frames=[r.stdout[i:i+size] for i in range(0,len(r.stdout)-size+1,size)]
    diffs=[sum(abs(x-y) for x,y in zip(a,b))/size
           for a,b in zip(frames,frames[1:])]
    return stepped_from_diffs(diffs,fps)
def format_verdict(width,height,fps):
    """Delivery-format verdict. Measured 2026-12-26: honey-golden-v2
    downscaled to 360x640 and re-timed to 12fps both scored 85 = the
    1080x1920/30 original -- probe read width/height/fps but only
    verticality was ever judged, so a blurry or choppy export passed
    every gate. Production spec is 1080x1920 30fps; floor 720x1280
    and 24fps, cap 40 each. Pure for testing."""
    defects=[]; caps=[]
    if width and height and (width<720 or height<1280):
        defects.append((f"low resolution {width}x{height} (<720x1280 floor, spec 1080x1920)",
            "re-render/export at 1080x1920; upscaling a low-res export does not restore detail"))
        caps.append(("low resolution",40))
    if fps and fps<24:
        defects.append((f"low frame rate {fps:g} fps (<24 floor, spec 30)",
            "re-render at 30fps from source; frame duplication of a 12fps export stays choppy"))
        caps.append(("low frame rate",40))
    # 2026-12-26: a 3:4 vertical export (1080x1440) cleared the
    # 720x1280 floor and verticality, so it passed uncapped -- the
    # feed letterboxes/crops it and the hook frame is not the frame
    # composed. Spec ratio 9:16; >3% deviation (vertical only --
    # landscape already defects as not-vertical) caps at 40.
    if width and height and width<height:
        ratio=width/height; spec=9/16
        if abs(ratio-spec)/spec>0.03:
            defects.append((f"aspect ratio {width}x{height} ({ratio:.3f}) is not 9:16 ({spec:.3f})",
                "re-render at 1080x1920 9:16; a 3:4/4:5 export gets letterboxed/cropped in feed"))
            caps.append(("aspect ratio",40))
    return {"defects":defects,"caps":caps}

def critique(path,expect_caption=None,caption_at=None,tessdata=None):
    m=probe(path); defects=[]
    if not m["duration_s"] or not m["width"]:
        # Found 2026-12-23: a missing file scored 100 with zero defects.
        m.update({"freeze_starts_s":[],"silences_over_0.22s":0,"silence_total_s":0,
                  "scene_changes_s":[],"semantic_changes_s":[],"ahash_max_distance_2s":0,
                  "hook_motion_0_2s":0,"dead_zones_s":[],
                  "loudness_lufs":None,"true_peak_dbtp":None,"segment_loudness_jumps":[],
                  "leading_silence_s":None,"trailing_silence_s":None,"silence_ratio":None,
                  "repeated_shots":[],"black_segments":[],"white_segments":[],"freeze_segments":[],
                  "channel_rms_db":[],"channel_correlation":None,
                  "blur_median":None,"blur_soft_frac":None,
                  "saturation_median":None,
                  "first_frame_mean":None,"first_frame_std":None,"score_proxy":0,
                  # 2026-12-26: early return carried no score_caps, so
                  # simulate.rank_score (100-15/defect, caps applied)
                  # ranked a missing/failed render 85, above a clean
                  # variant with 3 minor defects (55) - the learner
                  # could mutate toward failed renders. Cap hard at 0.
                  "score_caps":[{"reason":"unreadable or missing input","cap":0}],
                  "stepped_animation":{"defects":[],"cycles":0,"coverage":0,
                                       "median_hold_frames":0,"effective_fps":None},
                  "defects":[{"defect":"unreadable or missing input (no video stream/duration)",
                              "repair":"fix the path/render first; never trust a score for an unprobed file"}]})
        return m
    if m["duration_s"] and m["duration_s"]<25: defects.append(("duration<25s (sample/proxy only)","extend to 30-40s for production"))
    if m["width"] and m["height"] and m["width"]>=m["height"]: defects.append(("not vertical","render 1080x1920"))
    _fv=format_verdict(m["width"],m["height"],m["fps"]); defects.extend(_fv["defects"])
    # 2026-12-25: a Reel once reached the owner with no sound; a missing
    # audio stream produced loudness=None and no defect at all.
    if not m["has_audio"]: defects.append(("no audio stream (silent Reel)","mux the voice track and re-critique; never schedule a silent file"))
    # Black first frame passes hook_motion (black->scene is a huge distance)
    # yet the feed shows a black thumbnail and the hook second is wasted.
    _hashes,means=_sample_hashes(path)
    m["first_frame_mean"]=round(means[0],1) if means else None
    # Uniform first frame (white/blue/gray card, fade-from-white) games
    # hook_motion exactly like black did: measured 2026-12-25 white-first
    # and blue-first scored 55 vs clean 40. Mean alone misses it (blue
    # luma ~28, gray ~128); spatial std at 54x96 separates solid cards
    # (std<=0.1) from textured/real frames (gradient 16.7, real honey
    # Reel 50.0, heavy noise 4.5). 8x8 std is useless: noise averages
    # to 1.9 there. Threshold 2.0; blurred near-uniform close-ups are
    # the documented borderline.
    m["first_frame_std"]=first_frame_std(path)
    # threshold 12: pure black ~0; saturated blue luma ~16 must not false-fire
    if means and means[0]<12: defects.append((f"black/near-black first frame (mean {m['first_frame_mean']}/255)","open on the phenomenon frame itself; move any fade-in after the hook"))
    elif m["first_frame_std"] is not None and m["first_frame_std"]<=2.0:
        defects.append((f"uniform/blank first frame (std {m['first_frame_std']}, mean {m['first_frame_mean']}/255)","open on the phenomenon frame itself; a solid colour card wastes the hook second and the thumbnail"))
    # one decode for freeze+scene (2026-12-23: critique took ~20s on a 12s
    # proxy across 5 separate decodes); split feeds both filters.
    r=run(["ffmpeg","-i",path,"-filter_complex",
           "[0:v]split=2[a][b];[a]freezedetect=n=-60dB:d=1.5[fa];"
           "[b]select='gt(scene,0.35)',showinfo[fb]",
           "-map","[fa]","-map","[fb]","-f","null","-"])
    freezes=re.findall(r"freeze_start: ([\d.]+)",r.stderr)
    m["freeze_starts_s"]=[float(x) for x in freezes]
    _fdurs=[float(x) for x in re.findall(r"freeze_duration: ([\d.]+)",r.stderr)]
    _fsegs=list(zip(m["freeze_starts_s"],_fdurs))
    if freezes: defects.append((f"freeze/static from {freezes[0]}s","semantic scene change every ~2s: transform/reveal/zoom, not background particles"))
    times=[float(x) for x in re.findall(r"pts_time:([\d.]+)",r.stderr)]
    m["scene_changes_s"]=times
    r=run(["ffmpeg","-i",path,"-af","silencedetect=n=-45dB:d=0.22","-f","null","-"])
    sils=re.findall(r"silence_duration: ([\d.]+)",r.stderr)
    m["silences_over_0.22s"]=len(sils); m["silence_total_s"]=round(sum(map(float,sils)),2)
    _starts=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",r.stderr)]
    _ends=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",r.stderr)]
    if len(_ends)<len(_starts): _ends.append(m["duration_s"])
    _sil_segments=list(zip(_starts,_ends))
    if sils: defects.append((f"{len(sils)} silences >0.22s ({m['silence_total_s']}s)","auto-editor/ffmpeg silenceremove with margin, verify sentence joins by ear"))
    sem,maxd=ahash_semantic_changes(path)
    m["semantic_changes_s"]=sem; m["ahash_max_distance_2s"]=maxd
    if m["duration_s"]>=6 and len(sem)<max(1,int(m["duration_s"]//4)):
        defects.append(("too few semantic scene changes","new layer/transform every 2-2.5s tied to spoken word"))
    m["hook_motion_0_2s"]=hook_motion(path)
    if m["duration_s"]>=2 and m["hook_motion_0_2s"]<6:
        defects.append((f"static hook: visual distance {m['hook_motion_0_2s']} in first 2s",
                        "open on the transformation itself: layer grows/flips/reveals within 0-2s, question on screen"))
    m["dead_zones_s"]=dead_zones(sem,m["duration_s"]) if m["duration_s"]>=6 else []
    if m["dead_zones_s"]:
        z=max(m["dead_zones_s"],key=lambda z:z["gap_s"])
        mid=round((z["from_s"]+z["to_s"])/2,1)
        defects.append((f"dead zone {z['from_s']}-{z['to_s']}s ({z['gap_s']}s no meaning change, predicted exit)",
                        f"insert a meaning change near {mid}s: reveal/transform tied to the spoken word, then re-critique"))
    r=run(["ffmpeg","-i",path,"-af","loudnorm=print_format=json","-f","null","-"])
    mm=re.search(r'"input_i"\s*:\s*"(-?[\d.]+)"',r.stderr)
    m["loudness_lufs"]=float(mm.group(1)) if mm else None
    # Far-off loudness (2026-12-26): -30.54 LUFS scored 70 uncapped;
    # see loudness_verdict.
    _lv=loudness_verdict(m["loudness_lufs"])
    defects.extend(_lv["defects"])
    # Truncated audio stream (2026-12-26): scored 85 = clean; see
    # stream_duration_verdict.
    _sdv=stream_duration_verdict(m.get("video_duration_s"),
                                 m.get("audio_duration_s"),m["has_audio"])
    defects.extend(_sdv["defects"])
    # A/V sync offset (2026-12-26): +0.589s audio start scored 85 =
    # clean; see av_sync_verdict.
    _avv=av_sync_verdict(m.get("video_start_s"),m.get("audio_start_s"),
                         m["has_audio"])
    m["av_offset_s"]=(round(m["audio_start_s"]-m["video_start_s"],3)
        if m.get("audio_start_s") is not None
        and m.get("video_start_s") is not None else None)
    defects.extend(_avv["defects"])
    # Dead channel / out of phase (2026-12-26): left-only stereo
    # scored 85 = clean; see channel_verdict.
    if m["has_audio"] and (m.get("audio_channels") or 0)>=2:
        m["channel_rms_db"],m["channel_correlation"]=channel_stats(path)
    else:
        m["channel_rms_db"],m["channel_correlation"]=[],None
    _cv=channel_verdict(m["channel_rms_db"],m["channel_correlation"],
                        m.get("audio_channels"))
    defects.extend(_cv["defects"])
    # Telephone sample rate (2026-12-26): 8kHz scored 85 = clean; see
    # sample_rate_verdict.
    _srv=sample_rate_verdict(m.get("audio_sample_rate"),m["has_audio"])
    defects.extend(_srv["defects"])
    # Soft/over-compressed (2026-12-27): CRF45 scored 85 = clean; see
    # blur_verdict. Metrics recorded for the maker/simulate path.
    _blur=blur_values(path)
    _finite=[b for b in _blur if b==b and abs(b)!=float("inf")]
    m["blur_median"]=round(statistics.median(_finite),2) if _finite else None
    m["blur_soft_frac"]=round(sum(1 for b in _finite if b>7)/len(_finite),2) if _finite else None
    _blv=blur_verdict(_blur)
    defects.extend(_blv["defects"])
    # Monochrome export (2026-12-27): hue=s=0 keeps luma identical, so
    # no luma/hash check fires; see saturation_verdict.
    _sat=saturation_values(path)
    _sat_finite=[b for b in _sat if b==b and abs(b)!=float("inf")]
    m["saturation_median"]=round(statistics.median(_sat_finite),2) if _sat_finite else None
    _stv=saturation_verdict(_sat)
    defects.extend(_stv["defects"])
    # Integrated loudness can pass while peaks clip on platform transcode.
    tp=re.search(r'"input_tp"\s*:\s*"(-?[\d.]+)"',r.stderr)
    m["true_peak_dbtp"]=float(tp.group(1)) if tp else None
    if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"]>-1.0:
        defects.append((f"true peak {m['true_peak_dbtp']} dBTP > -1.0 (clipping risk)","limit/normalize with TP=-1.5 ceiling, then re-measure"))
    # Silent track / late voice (2026-12-26): both scored 85 = the clean
    # original before this verdict; see silence_verdict.
    _sv=silence_verdict(_sil_segments,m["duration_s"],m["has_audio"],
                        m["loudness_lufs"])
    m["leading_silence_s"]=_sv["leading_silence_s"]
    m["trailing_silence_s"]=_sv["trailing_silence_s"]
    m["silence_ratio"]=_sv["silence_ratio"]
    defects.extend(_sv["defects"])
    # Integrated loudness passes while one segment is far quieter/louder
    # than the rest; see segment_loudness_jumps calibration.
    m["segment_loudness_jumps"]=segment_loudness_jumps(path) if m["has_audio"] else []
    if m["segment_loudness_jumps"]:
        j=m["segment_loudness_jumps"][0]
        defects.append((f"segment loudness jump at {j['t']}s (deviation {j['dev_db']} dB vs median segment, sustained)","re-gain that sentence/scene take to match the rest, then re-measure; integrated LUFS alone will not show it"))
    # Burned-caption text was invisible to critique: merged/wrong caption
    # words passed every pixel/audio check (2026-12-25). Opt-in because
    # it needs the script line + Tesseract; unavailable OCR is a defect,
    # not a silent pass.
    m["caption_ocr"]=None
    if expect_caption:
        at=caption_at if caption_at is not None else round(m["duration_s"]/2,2)
        txt=caption_ocr(path,at,tessdata=tessdata)
        m["caption_ocr"]={"at_s":at,"expected":expect_caption,"read":txt}
        if txt is None:
            defects.append(("caption OCR unavailable (tesserocr/tessdata missing)",
                            "install tesserocr + eng.traineddata isolated, or verify caption by eye; do not schedule unverified"))
        else:
            ok,exp,got=caption_words_match(expect_caption,txt)
            if not ok:
                defects.append((f"burned caption reads {got} != script {exp}",
                                "fix caption text/spacing in the job file and re-render; merged or wrong words bar scheduling"))
    # Stepped animation (frame-duplicated render/AI clip) passed every
    # check above: freezedetect needs >=1.5s holds, hook/semantic sample
    # at 0.5s. step_guard.py measured it standalone since 2026-12-24 but
    # was never wired in (2026-12-25 A/B: smooth 55 = stepped 55).
    m["stepped_animation"]=stepped_animation(path,m["fps"])
    for d in m["stepped_animation"]["defects"]:
        defects.append((d,"re-render at full frame rate; do not duplicate frames or hold stills"))
    # Repeated shot (2026-12-26): 12-17s replaced by a copy of 2-7s
    # scored 85 = clean; cuts counted as semantic changes. See
    # repeated_shot_verdict.
    _rv=repeated_shot_verdict(_hashes,means)
    m["repeated_shots"]=_rv["repeats"]
    defects.extend(_rv["defects"])
    # Black segment (2026-12-26): 3s black at 10s scored 65 uncapped;
    # see black_segment_verdict.
    _bv=black_segment_verdict(means)
    m["black_segments"]=_bv["segments"]
    defects.extend(_bv["defects"])
    # White segment (2026-12-26): 3s white at 10s scored 65 uncapped;
    # see white_segment_verdict.
    _wv=white_segment_verdict(means)
    m["white_segments"]=_wv["segments"]
    defects.extend(_wv["defects"])
    # Frozen segment (2026-12-26): 3s held textured frame at 10s
    # scored 65 uncapped; see freeze_segment_verdict. The generic
    # freeze defect above stays; this adds the hard cap.
    _fv2=freeze_segment_verdict(_fsegs)
    m["freeze_segments"]=_fv2["segments"]
    defects.extend(_fv2["defects"])
    m["defects"]=[{"defect":d,"repair":r} for d,r in defects]
    score=max(0,100-15*len(defects)-5*len(freezes))
    # Hard-fail caps (2026-12-25, real-reel A/B): a planted black first
    # 0.5s scored 55 vs the original's 40 because black->scene inflates
    # hook_motion and fakes a semantic change, erasing two defects.
    # A hard defect must never outscore the clean original.
    caps=[]
    if not m["has_audio"]: caps.append(("no audio stream",20))
    caps.extend(_sv["caps"])
    caps.extend(_rv["caps"])
    caps.extend(_bv["caps"])
    caps.extend(_wv["caps"])
    caps.extend(_fv2["caps"])
    caps.extend(_lv["caps"])
    caps.extend(_sdv["caps"])
    caps.extend(_avv["caps"])
    caps.extend(_cv["caps"])
    caps.extend(_srv["caps"])
    caps.extend(_blv["caps"])
    caps.extend(_stv["caps"])
    caps.extend(_fv["caps"])
    if m["first_frame_mean"] is not None and m["first_frame_mean"]<12:
        caps.append(("black/near-black first frame",20))
    elif m.get("first_frame_std") is not None and m["first_frame_std"]<=2.0:
        caps.append(("uniform/blank first frame",20))
    if m["freeze_starts_s"] and m["freeze_starts_s"][0]<0.5:
        caps.append(("freeze from 0s",20))
    if m["true_peak_dbtp"] is not None and m["true_peak_dbtp"]>-1.0:
        caps.append(("true peak clipping",40))
    if m.get("stepped_animation",{}).get("defects"):
        caps.append(("stepped animation",40))
    m["score_caps"]=[{"reason":r,"cap":c} for r,c in caps]
    for _,c in caps: score=min(score,c)
    m["score_proxy"]=score
    return m
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("video")
    ap.add_argument("--expect-caption",help="script line burned at --caption-at")
    ap.add_argument("--caption-at",type=float)
    ap.add_argument("--tessdata",help="dir holding eng.traineddata")
    a=ap.parse_args()
    print(json.dumps(critique(a.video,expect_caption=a.expect_caption,
        caption_at=a.caption_at,tessdata=a.tessdata),ensure_ascii=False,indent=1))
