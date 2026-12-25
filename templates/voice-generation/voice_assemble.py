"""Assemble per-sentence TTS clips into one narration with honest timing.

Measured defect (2026-12-25, Kokoro am_fenrir speed 0.88, 10 honey
sentences): every raw clip carries internal head silence (mean 0.045s)
and tail silence (mean 0.115s). Inserting a declared 0.24s gap between
raw clips produced effective silence of 0.355-0.480s (mean 0.406s),
and voice-times/captions built from clip boundaries drifted from the
actual speech onset/offset by up to 0.21s -- invisible to any gate that
compares captions against the same declared times.

Fix: trim each clip to its voiced span (5ms RMS windows, -40 dBFS,
10ms safety pad kept), then insert an exact gap. Emitted sentence
times are true onset/offset, so caption drift gates measure reality.
"""
import numpy as np

SR = 24000


def voiced_span(a, sr=SR, thr_db=-40.0, pad_s=0.010):
    """Return (start_s, end_s) of voiced audio inside clip a."""
    w = max(1, int(0.005 * sr))
    n = len(a) // w
    if n == 0:
        return 0.0, len(a) / sr
    rms = np.sqrt((a[: n * w].reshape(n, w) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms + 1e-12)
    on = np.where(db > thr_db)[0]
    if len(on) == 0:
        return 0.0, len(a) / sr
    start = max(0.0, on[0] * 0.005 - pad_s)
    end = min(len(a) / sr, (on[-1] + 1) * 0.005 + pad_s)
    return start, end


def assemble(clips, texts, gap_s=0.11, head_s=0.04, tail_s=0.25, sr=SR):
    """clips: list of float32 arrays. Returns (audio, voice_times dict).

    Sentence start/end in voice_times are the trimmed clip boundaries
    (within pad_s of true onset/offset), gap between sentences is
    exactly gap_s of silence, head/tail are exact.
    """
    trimmed = []
    for a in clips:
        s, e = voiced_span(a, sr)
        trimmed.append(a[int(s * sr): int(e * sr)])
    out = [np.zeros(int(head_s * sr), dtype="float32")]
    times, t = [], head_s
    for i, (text, a) in enumerate(zip(texts, trimmed)):
        dur = len(a) / sr
        times.append({"text": text, "start": round(t, 3),
                      "end": round(t + dur, 3)})
        out.append(a.astype("float32"))
        t += dur
        if i < len(trimmed) - 1:
            out.append(np.zeros(int(gap_s * sr), dtype="float32"))
            t += gap_s
    out.append(np.zeros(int(tail_s * sr), dtype="float32"))
    total = t + tail_s
    words = sum(len(x.split()) for x in texts)
    return np.concatenate(out), {
        "sentences": times, "total": round(total, 3),
        "gap_s": gap_s, "words": words,
        "wpm_wall": round(words / total * 60),
    }
