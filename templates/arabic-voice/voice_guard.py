#!/usr/bin/env python3
"""Voice guard for rendered Arabic narration WAV (stdlib only, MIT, ours).

Capability 3 (correct Arabic voice) is checked on the script by
tashkeel_gate.py before synthesis; this guard checks the rendered audio
before mixing, catching defects a listener would reject:

- clipping / peak above -1 dBFS (distortion, no headroom for SFX);
- overall level far from the -14 LUFS delivery target (RMS proxy);
- leading/trailing silence > 0.35 s (dead hook / broken loop tail);
- internal pause > 0.50 s (dead air; > 0.22 s reported as warning,
  the production cut rule, but sentence pauses can be intentional);
- DC offset; sample rate below 16 kHz;
- duration vs script word count outside 1.6-3.8 words/s when --script
  is given (artificial speed-up / truncated render suspicion).

It cannot judge pronunciation or tashkeel: human listening stays final.
"""
import argparse, array, json, math, sys, wave

def load(path):
    with wave.open(path, "rb") as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
        raw = w.readframes(n)
    if sw == 2:
        a = array.array("h"); a.frombytes(raw); vals = [x / 32768.0 for x in a]
    elif sw == 1:
        vals = [(b - 128) / 128.0 for b in raw]
    else:
        raise ValueError(f"unsupported sample width {sw}")
    if ch > 1:
        vals = [sum(vals[i:i+ch]) / ch for i in range(0, len(vals) - ch + 1, ch)]
    return sr, vals

def analyze(path, script=None):
    sr, v = load(path)
    dur = len(v) / sr
    peak = max(max(v, default=0.0), -min(v, default=0.0))
    dc = sum(v) / max(len(v), 1)
    clipped = sum(1 for x in v[::7] if abs(x) >= 0.999) / max(len(v[::7]), 1)
    fr = max(int(sr * 0.01), 1)
    frame_rms = []
    for i in range(0, len(v), fr):
        seg = v[i:i+fr]
        frame_rms.append(math.sqrt(sum(x*x for x in seg) / len(seg)))
    rms = math.sqrt(sum(x*x for x in frame_rms) / max(len(frame_rms), 1))
    loud = [x > 0.01 for x in frame_rms]
    first = next((i for i, x in enumerate(loud) if x), len(loud))
    last = next((i for i in range(len(loud)-1, -1, -1) if loud[i]), -1)
    head, tail = first * 0.01, (len(loud) - 1 - last) * 0.01 if last >= 0 else dur
    gaps, run = [], 0
    for i in range(first, last + 1):
        if not loud[i]:
            run += 1
        else:
            if run: gaps.append(run * 0.01)
            run = 0
    max_gap = max(gaps, default=0.0)
    defects, warnings = [], []
    if clipped > 0.0001 or peak > 0.89: defects.append(f"peak/clipping: peak={peak:.3f} clipped={clipped:.4%}")
    rms_db = 20 * math.log10(rms) if rms > 0 else -999
    if rms_db < -30: defects.append(f"too quiet: RMS {rms_db:.1f} dBFS")
    elif rms_db > -10: defects.append(f"too loud: RMS {rms_db:.1f} dBFS")
    if head > 0.35: defects.append(f"leading silence {head:.2f}s > 0.35s")
    if tail > 0.35: defects.append(f"trailing silence {tail:.2f}s > 0.35s")
    if max_gap > 0.50: defects.append(f"internal pause {max_gap:.2f}s > 0.50s")
    elif max_gap > 0.22: warnings.append(f"internal pause {max_gap:.2f}s > 0.22s cut rule")
    if abs(dc) > 0.01: defects.append(f"DC offset {dc:.3f}")
    if sr < 16000: warnings.append(f"sample rate {sr} < 16000")
    wps = None
    if script:
        words = len(script.split())
        speech = max(dur - head - tail, 0.01)
        wps = words / speech
        if wps > 3.8: defects.append(f"speech too fast/truncated: {wps:.2f} words/s")
        elif wps < 1.6: defects.append(f"speech too slow/padded: {wps:.2f} words/s")
    return {"pass": not defects, "defects": defects, "warnings": warnings,
            "metrics": {"duration_s": round(dur, 3), "peak": round(peak, 4),
                        "rms_dbfs": round(rms_db, 2), "head_silence_s": round(head, 3),
                        "tail_silence_s": round(tail, 3), "max_pause_s": round(max_gap, 3),
                        "dc": round(dc, 5), "sample_rate": sr,
                        "words_per_s": round(wps, 2) if wps else None}}

if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("wav"); p.add_argument("--script")
    a = p.parse_args()
    import os
    script = open(a.script, encoding="utf-8").read() if a.script and os.path.isfile(a.script) else a.script
    r = analyze(a.wav, script)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["pass"] else 1)
