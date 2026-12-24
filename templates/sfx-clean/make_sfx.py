#!/usr/bin/env python3
"""Deterministic clean non-musical SFX for Reels: pop/tick/whoosh/ding/swipe/thud.

Stdlib only, no samples, no music. Every sound is synthesized from math, so
output rights are the user's own. Peak is normalized to -12 dBFS by default
so a voice track normalized near -14 LUFS stays dominant; mix SFX under
voice, never over it. Durations are fixed (unlike random preset generators
whose click varied 0.002-0.633 s in our 2026-12-23 A/B).

Usage: python3 make_sfx.py OUTDIR [--peak-db -12] [--seed N]
Writes pop/tick/whoosh/ding/swipe/thud .wav (48 kHz mono 16-bit) + sfx.json
manifest (sync_at_s + sha256 per file) and prints measured stats as JSON.
--seed N (default 0 = original four sounds byte-identical) renders a
deterministic variant take: same seed = same bytes, different seed = a
different noise take / slight pitch shift, so repeated transitions in one
Reel do not machine-gun the identical whoosh (lesson: sfxwright/
uppercut-sound-effect-synth seeded takes, 2026-12-24; neither adopted -
execution-risk / cap - the seeded-take + manifest-hash pattern is ours).
"""
import argparse, hashlib, json, math, os, random, struct, wave

SR = 48000

def _env(n, attack=0.005, decay_pow=2.0):
    a = max(1, int(attack * SR))
    return [min(1.0, i / a) * (1 - i / n) ** decay_pow for i in range(n)]

def pop(dur=0.12, seed=0):
    n = int(dur * SR); out = []; phase = 0.0; env = _env(n)
    scale = 1.0 + ((seed * 37) % 11 - 5) * 0.02 if seed else 1.0
    for i in range(n):
        t = i / SR; f = 620 * scale * (180 / 620) ** (t / dur)  # pitch drop
        phase += 2 * math.pi * f / SR
        out.append(math.sin(phase) * env[i])
    return out

def tick(dur=0.035, seed=0):
    n = int(dur * SR); rnd = random.Random(7 + seed * 101); out = []; lp = 0.0; env = _env(n, 0.001, 3.0)
    for i in range(n):
        t = i / SR
        lp += 0.35 * (rnd.uniform(-1, 1) - lp)  # softened noise click
        out.append((lp * 0.7 + 0.5 * math.sin(2 * math.pi * 2100 * t)) * env[i])
    return out

def whoosh(dur=0.35, seed=0):
    n = int(dur * SR); rnd = random.Random(11 + seed * 131); out = []; lp = 0.0; prev = 0.0
    for i in range(n):
        x = i / n
        coeff = 0.02 + 0.5 * math.sin(math.pi * x) ** 2  # sweep opens then closes
        lp += coeff * (rnd.uniform(-1, 1) - lp)
        hp = lp - prev; prev = lp  # crude high-pass keeps it airy, not rumbly
        out.append(hp * 2.2 * math.sin(math.pi * x) ** 1.5)
    return out

def ding(dur=0.40, seed=0):
    n = int(dur * SR); out = []
    for i in range(n):
        t = i / SR
        out.append((math.sin(2 * math.pi * 1568 * t) + 0.35 * math.sin(2 * math.pi * 3136 * t))
                   * math.exp(-9 * t) * min(1.0, i / (0.003 * SR)))
    return out

def swipe(seed=0):
    """Short whoosh (0.18s) for a fast element slide-in; peak mid-way."""
    return whoosh(dur=0.18, seed=seed + 500)

def thud(dur=0.22, seed=0):
    """Soft low landing hit for a reveal: pitch drop 140->55Hz, fast decay.
    Non-tonal in context (single hit, no sustained pitch); guard-checked."""
    n = int(dur * SR); out = []; phase = 0.0
    scale = 1.0 + ((seed * 53) % 7 - 3) * 0.03 if seed else 1.0
    for i in range(n):
        t = i / SR; f = 140 * scale * (55 / 140) ** (t / dur)
        phase += 2 * math.pi * f / SR
        out.append(math.sin(phase) * math.exp(-14 * t) * min(1.0, i / (0.004 * SR)))
    return out

SOUNDS = {"pop": pop, "tick": tick, "whoosh": whoosh, "ding": ding,
          "swipe": swipe, "thud": thud}

def write_wav(path, samples, peak_db=-12.0):
    peak = max(abs(s) for s in samples) or 1.0
    gain = (10 ** (peak_db / 20)) / peak
    frames = b"".join(struct.pack("<h", int(max(-1, min(1, s * gain)) * 32767)) for s in samples)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(frames)
    rms = math.sqrt(sum((s * gain) ** 2 for s in samples) / len(samples))
    # Sync metadata (lesson from wyzowl/sfx-kit CC0 catalogue, 2026-12-24):
    # place a sound at (moment - sync_at_s), never start-at-moment. Our
    # whoosh peaks 0.194s after its start, so start-at-cut lands the hit
    # ~6 frames late. onset/body_end use a -40dB-of-peak threshold.
    pk = max(range(len(samples)), key=lambda i: abs(samples[i]))
    thr = peak * 0.01
    onset = next(i for i, v in enumerate(samples) if abs(v) > thr)
    body_end = len(samples) - next(i for i, v in enumerate(reversed(samples))
                                   if abs(v) > thr)
    return {"file": os.path.basename(path),
            "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(),
            "duration_s": round(len(samples) / SR, 3),
            "peak_dbfs": round(20 * math.log10(peak * gain), 2),
            "rms_dbfs": round(20 * math.log10(rms), 2),
            "sync_at_s": round(pk / SR, 3), "onset_s": round(onset / SR, 3),
            "body_end_s": round(body_end / SR, 3)}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("outdir")
    ap.add_argument("--peak-db", type=float, default=-12.0)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args(); os.makedirs(a.outdir, exist_ok=True)
    manifest = [write_wav(os.path.join(a.outdir, k + ".wav"), fn(seed=a.seed), a.peak_db)
                for k, fn in SOUNDS.items()]
    with open(os.path.join(a.outdir, "sfx.json"), "w") as f:
        json.dump({"place_rule": "start = moment - sync_at_s", "seed": a.seed,
                   "sounds": manifest},
                  f, indent=1)
    print(json.dumps(manifest, indent=1))

if __name__ == "__main__":
    main()
