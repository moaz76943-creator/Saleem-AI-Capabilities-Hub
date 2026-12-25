#!/usr/bin/env python3
"""Verify planned SFX actually landed in the FINAL mix, on time, at level.

sfx_guard.py checks a file BEFORE mixing; nothing checked the result.
A dropped ffmpeg input, amix normalize=1, a wrong adelay, or volume
0.01 instead of 0.10 all pass every pre-mix gate and the Reel ships
with the foley missing, late, or inaudible while the dossier claims
it is there. This guard template-matches each planned hit inside the
decoded final audio (normalized cross-correlation, FFT) and fails
closed on: corr < 0.45 (missing/buried), |lag| > 70 ms (misplaced;
AAC encoder delay measured +15 ms on honey-golden-v2, corr
0.997-1.000 at all 4 sentence-end cuts, 2026-12-25), or estimated
gain outside 0.3x-3x of the planned gain when the plan states one
(wide band: mono downmix path alone shifted est gain 0.10 -> 0.174
on the real file). Scope: hits placed in pauses/at cuts, our design.
A 62 ms click under speech is buried at any sane gain (corr 0.11-0.17
at gain 0.10, still <0.45 at 0.35) and this guard honestly reports
it missing/buried: place hits in pauses, or use a longer whoosh and
do not claim foley the final mix cannot show.

Usage:
  ffmpeg -i final.mp4 -vn -ac 1 -ar 48000 final.wav
  python3 sfx_placement_guard.py final.wav plan.json
plan.json: [{"at": 1.875, "file": "rollover2.wav", "gain": 0.10}, ...]
Template wavs are mono-mixed and linearly resampled to the final rate
if needed (convert with ffmpeg first for exactness). Needs numpy.
Prints JSON {pass, defects, hits}; exit 1 on any defect.
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sfx_guard import read_wav

CORR_MIN, LAG_MAX_MS, WINDOW_S = 0.45, 70.0, 0.40

def load(path, target_sr):
    xs, sr = read_wav(path)
    a = np.asarray(xs, dtype=np.float64)
    if sr != target_sr and len(a) > 1:
        n = max(1, round(len(a) * target_sr / sr))
        a = np.interp(np.linspace(0, len(a) - 1, n), np.arange(len(a)), a)
    return a

def match(final, sr, tpl, at):
    """Best normalized correlation of tpl starting within at+-WINDOW_S."""
    lo = max(0, int((at - WINDOW_S) * sr))
    hi = min(len(final), int((at + WINDOW_S) * sr) + len(tpl))
    seg = final[lo:hi]
    if len(seg) < len(tpl) or not np.any(tpl):
        return {"corr": 0.0, "lag_ms": None, "est_gain": 0.0}
    nfft = 1 << int(math.ceil(math.log2(len(seg) + len(tpl))))
    corr_raw = np.fft.irfft(np.fft.rfft(seg, nfft) *
                             np.conj(np.fft.rfft(tpl, nfft)), nfft)
    corr_raw = corr_raw[:len(seg) - len(tpl) + 1]
    pre = np.concatenate([[0.0], np.cumsum(seg * seg)])
    local_e = pre[len(tpl):len(tpl) + len(corr_raw)] - pre[:len(corr_raw)]
    tpl_e = float(tpl @ tpl)
    denom = np.sqrt(np.maximum(local_e, 1e-20) * tpl_e)
    ncc = corr_raw / denom
    k = int(np.argmax(ncc))
    return {"corr": round(float(ncc[k]), 3),
            "lag_ms": round(((lo + k) / sr - at) * 1000),
            "est_gain": round(float(corr_raw[k] / tpl_e), 4)}

def check(final_path, plan):
    xs, sr = read_wav(final_path)
    final = np.asarray(xs, dtype=np.float64)
    defects, hits = [], []
    for i, hit in enumerate(plan):
        tpl = load(hit["file"], sr)
        m = match(final, sr, tpl, float(hit["at"]))
        m.update({"at": hit["at"], "file": os.path.basename(hit["file"])})
        hits.append(m)
        if m["corr"] < CORR_MIN:
            defects.append(f"hit {i} at {hit['at']}s ({m['file']}): corr "
                           f"{m['corr']} < {CORR_MIN}: SFX missing or buried "
                           f"in final mix (dropped input / amix normalize / "
                           f"gain too low?)")
        elif abs(m["lag_ms"]) > LAG_MAX_MS:
            defects.append(f"hit {i} at {hit['at']}s ({m['file']}): landed "
                           f"{m['lag_ms']}ms from plan (> {LAG_MAX_MS:.0f}ms): "
                           f"hit misses the visual cut")
        gain = hit.get("gain")
        if gain and m["corr"] >= CORR_MIN and not (0.3 * gain <= m["est_gain"] <= 3 * gain):
            defects.append(f"hit {i} at {hit['at']}s ({m['file']}): est gain "
                           f"{m['est_gain']} vs planned {gain}: level wrong "
                           f"in final mix")
    return defects, hits

def main():
    defects, hits = check(sys.argv[1], json.load(open(sys.argv[2])))
    print(json.dumps({"pass": not defects, "defects": defects, "hits": hits},
                     ensure_ascii=False, indent=1))
    sys.exit(1 if defects else 0)

if __name__ == "__main__":
    main()
