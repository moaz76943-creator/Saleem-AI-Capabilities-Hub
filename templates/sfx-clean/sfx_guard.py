#!/usr/bin/env python3
"""Guard any clean-SFX wav before mixing it under an Arabic voice track.

Capability 4+2 (meaning-change beat + hook): an SFX must mark the beat
without competing with pronunciation and without reading as music.
Checks (stdlib only): clipping, peak above -6 dBFS, duration > 0.8 s,
head silence > 60 ms (late hit), tail mostly silence, DC offset, and
sustained flat tonal energy (music risk). With --voice/--at it also
flags masking: SFX RMS within 8 dB of the voice RMS at the placement.

Usage: python3 sfx_guard.py sfx.wav [--voice voice.wav --at 1.85]
Prints JSON {pass, defects, metrics}; exit 1 on any defect.
Human ear stays the final judge of "does this read as music".
"""
import argparse, json, math, struct, sys, wave

def read_wav(path):
    with wave.open(path, "rb") as w:
        ch, sw, sr, n = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
        raw = w.readframes(n)
    if sw == 2:
        vals = struct.unpack("<%dh" % (len(raw) // 2), raw)
        samples = [v / 32768.0 for v in vals]
    elif sw == 1:
        samples = [(b - 128) / 128.0 for b in raw]
    else:
        raise ValueError(f"unsupported sample width {sw} (convert to 16-bit wav)")
    if ch > 1:  # downmix by averaging channels
        samples = [sum(samples[i:i + ch]) / ch for i in range(0, len(samples) - ch + 1, ch)]
    return samples, sr

def rms(xs):
    return math.sqrt(sum(x * x for x in xs) / len(xs)) if xs else 0.0

def db(x):
    return round(20 * math.log10(x), 2) if x > 0 else -120.0

def check(samples, sr, voice=None, at=None):
    defects = []
    if not samples:
        return ["empty"], {}
    dur = len(samples) / sr
    peak = max(abs(s) for s in samples)
    clipped = sum(1 for s in samples if abs(s) >= 0.999)
    dc = sum(samples) / len(samples)
    thresh = 0.01 * peak if peak else 0
    head = next((i for i, s in enumerate(samples) if abs(s) > thresh), len(samples)) / sr
    tail_start = next((i for i in range(len(samples) - 1, -1, -1)
                       if abs(samples[i]) > thresh), 0)
    tail_silence = (len(samples) - 1 - tail_start) / sr
    third = max(1, len(samples) // 3)
    first_rms, last_rms = rms(samples[:third]), rms(samples[-third:])
    # Pitch strength: normalized autocorrelation peak (80-2000 Hz) on a
    # downsampled middle segment. A sustained tone scores near 1; noise
    # whoosh/clicks score low. (ZCR regularity was tried first and
    # false-flagged our own low-passed whoosh, 2026-12-24 simulation.)
    ds = samples[::4]; dsr = sr / 4
    mid = ds[len(ds) // 3: len(ds) // 3 + int(0.1 * dsr)] or ds
    energy = sum(x * x for x in mid)
    pitch_strength = 0.0
    if energy > 0 and len(mid) > 200:
        lo, hi = max(2, int(dsr / 2000)), min(len(mid) // 2, int(dsr / 80))
        for lag in range(lo, hi):
            corr = sum(mid[i] * mid[i + lag] for i in range(len(mid) - lag))
            pitch_strength = max(pitch_strength, corr / energy)
    if clipped:
        defects.append(f"clipping: {clipped} samples at full scale")
    if db(peak) > -6:
        defects.append(f"peak {db(peak)} dBFS > -6: competes with voice, normalize to -12")
    if dur > 0.8:
        defects.append(f"duration {dur:.2f}s > 0.8s: sustained sound risks reading as music")
    if head > 0.06:
        defects.append(f"head silence {head*1000:.0f}ms > 60ms: hit lands late on the beat")
    if dur > 0 and tail_silence > 0.4 * dur:
        defects.append(f"tail silence {tail_silence:.2f}s is >40% of file: trim before placing")
    if abs(dc) > 0.02:
        defects.append(f"DC offset {dc:.3f}: clicks on mix, high-pass or regenerate")
    if dur > 0.25 and first_rms > 0 and last_rms > 0.5 * first_rms and pitch_strength > 0.85:
        defects.append("sustained flat tonal energy: music risk, human ear gate required")
    metrics = {"duration_s": round(dur, 3), "peak_dbfs": db(peak),
               "rms_dbfs": db(rms(samples)), "head_silence_ms": round(head * 1000),
               "pitch_strength": round(pitch_strength, 3)}
    if voice is not None and at is not None:
        vs, vsr = voice
        start = int(at * vsr)
        seg = vs[start:start + int(dur * vsr)]
        if seg:
            v_db, s_db = db(rms(seg)), metrics["rms_dbfs"]
            metrics["voice_rms_dbfs_at_placement"] = v_db
            if v_db > -60 and s_db > v_db - 8:
                defects.append(f"masking: SFX RMS {s_db} within 8dB of voice {v_db} at {at}s")
    return defects, metrics

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sfx"); ap.add_argument("--voice"); ap.add_argument("--at", type=float)
    a = ap.parse_args()
    samples, sr = read_wav(a.sfx)
    voice = read_wav(a.voice) if a.voice else None
    defects, metrics = check(samples, sr, voice, a.at)
    print(json.dumps({"pass": not defects, "defects": defects, "metrics": metrics},
                     ensure_ascii=False, indent=1))
    sys.exit(1 if defects else 0)

if __name__ == "__main__":
    main()
