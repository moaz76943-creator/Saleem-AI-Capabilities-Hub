#!/usr/bin/env python3
"""First-frame hook checker (ours, MIT, stdlib+ffmpeg only).

Capability 2 of a million-view Reel: the first frame must be understood
instantly and the question must be open and short. This measures only
what pixels/text prove -- blank/black opening, low contrast in the
top text band, busy bottom UI zone (platform captions/buttons cover
it), static 0-2s, and a question over 9 words or not a question.
It cannot judge whether the image is beautiful or truly understood;
that stays a human/peer gate.

Usage: python3 hook_check.py reel.mp4 --question "لماذا يطفو الزيت؟"
Exit 1 when any defect is found.

Extension 2026-12-24 (hook/retention research cycle): the hook is
three channels -- visual, on-screen text, AND audio (most Reels views
are sound-on; a silent lead-in wastes the swipe-decision window).
Added gates: audio onset delay, dead tail (static + silent ending
signals "over" early and kills completion/loop), and loop-seam
distance first<->last frame (metric always; defect only with
--expect-loop, since a payoff ending is also legitimate).
"""
import argparse, json, math, subprocess, sys

QWORDS = ("لماذا", "كيف", "ماذا", "ما ", "هل", "أين", "متى", "من ",
          "why", "how", "what", "when", "where", "who", "can", "does")

def frame_gray(path, t=0.1, w=108, h=192):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path,
                        "-frames:v", "1", "-vf", f"scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    return r.stdout[:w * h], w, h

def stats(px):
    if not px:
        return 0.0, 0.0
    m = sum(px) / len(px)
    return m, math.sqrt(sum((p - m) ** 2 for p in px) / len(px))

def band(px, w, h, y0, y1):
    rows = [px[y * w:(y + 1) * w] for y in range(int(h * y0), int(h * y1))]
    return b"".join(rows)

def edge_density(px, w, h, y0, y1):
    """Fraction of pixels with a strong horizontal neighbour jump."""
    n = hits = 0
    for y in range(int(h * y0), int(h * y1)):
        row = px[y * w:(y + 1) * w]
        for a, b in zip(row, row[1:]):
            n += 1
            if abs(a - b) > 40:
                hits += 1
    return hits / n if n else 0.0

def hook_motion(path):
    """aHash distance 0s -> 1s/2s (same method as scripts/reels_critique)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                        "fps=2,scale=8:8,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    frames = [r.stdout[i:i + 64] for i in range(0, len(r.stdout) - 63, 64)]
    if len(frames) < 3:
        return 0
    def dist(a, b):
        ma, mb = sum(a) / 64, sum(b) / 64
        ha = sum(1 << i for i, p in enumerate(a) if p > ma)
        hb = sum(1 << i for i, p in enumerate(b) if p > mb)
        return bin(ha ^ hb).count("1") + min(16, int(abs(ma - mb) / 8))
    return max(dist(frames[0], frames[i]) for i in (2, min(len(frames) - 1, 4)))

def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0

def silence_spans(path):
    """[(start,end)] of silence below -40dB for >=0.25s; None if no audio."""
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-af",
                        "silencedetect=noise=-40dB:d=0.25", "-f", "null", "-"],
                       capture_output=True, text=True)
    if "does not contain any stream" in r.stderr or "Output file does not" in r.stderr:
        return None
    spans, start = [], None
    for line in r.stderr.splitlines():
        if "silence_start:" in line:
            start = float(line.rsplit(":", 1)[1])
        elif "silence_end:" in line and start is not None:
            spans.append((start, float(line.split("silence_end:")[1].split("|")[0])))
            start = None
    if start is not None:
        spans.append((start, duration(path)))
    return spans

def ahash_frame(path, t):
    px, w, h = frame_gray(path, t=t, w=8, h=8)
    if len(px) < 64:
        return None
    m = sum(px[:64]) / 64
    return sum(1 << i for i, p in enumerate(px[:64]) if p > m), m

def hash_dist(a, b):
    if not a or not b:
        return None
    return bin(a[0] ^ b[0]).count("1") + min(16, int(abs(a[1] - b[1]) / 8))

def beat_cadence(path):
    """Visual-change beats from aHash sampled every 0.5s.

    A beat = frame whose distance from the current stretch-start frame
    reaches >=6 (cumulative, so slow continuous motion still beats).
    Returns (beat_times, longest_static_stretch_s, second_beat_dist):
    second_beat_dist is the max distance from the 2s frame reached in
    the 2-5s window -- the payoff/reveal beat after the hook.
    """
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                        "fps=2,scale=8:8,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    frames = [r.stdout[i:i + 64] for i in range(0, len(r.stdout) - 63, 64)]
    if len(frames) < 4:
        return [], 0.0, None
    def dist(a, b):
        ma, mb = sum(a) / 64, sum(b) / 64
        ha = sum(1 << i for i, p in enumerate(a) if p > ma)
        hb = sum(1 << i for i, p in enumerate(b) if p > mb)
        return bin(ha ^ hb).count("1") + min(16, int(abs(ma - mb) / 8))
    beats, start, longest = [0.0], 0, 0.0
    for i in range(1, len(frames)):
        if dist(frames[start], frames[i]) >= 6:
            beats.append(i * 0.5)
            longest = max(longest, (i - start) * 0.5)
            start = i
    longest = max(longest, (len(frames) - 1 - start) * 0.5)
    second = None
    if len(frames) > 6:  # need a 2s frame (index 4) and window to 5s
        base = frames[4]
        second = max(dist(base, frames[i])
                     for i in range(5, min(len(frames), 11)))
    return beats, longest, second

def check(path, question="", expect_loop=False):
    defects = []
    px, w, h = frame_gray(path)
    if len(px) < w * h:
        return {"ok": False, "defects": ["unreadable video / no first frame"],
                "metrics": {}}
    mean, std = stats(px)
    top_mean, top_std = stats(band(px, w, h, 0.05, 0.28))
    bottom_edges = edge_density(px, w, h, 0.84, 1.0)
    motion = hook_motion(path)
    if std < 8:
        defects.append("blank/flat first frame (std<8): nothing to understand instantly")
    if mean < 18:
        defects.append("near-black first frame: viewer sees darkness, not the subject")
    if top_std < 18:
        defects.append("low contrast in top text band (std<18): hook text/subject "
                       "will not read at a glance -- add contrast panel or bolder subject")
    if bottom_edges > 0.025:  # seeded UI-zone text measured 0.047; clean=0.0
        defects.append("busy bottom 16% (UI zone): platform caption/buttons will "
                       "cover it -- move subject/text up")
    if motion < 6:
        defects.append(f"static hook: visual distance {motion} in first 2s -- "
                       "open on the transformation, not a still")
    words = question.split()
    if question:
        if len(words) > 9:
            defects.append(f"hook question {len(words)} words > 9: shorten to one open question")
        low = question.strip().lower()
        if not (low.endswith(("?", "؟")) or low.startswith(QWORDS)):
            defects.append("hook is not an open question (no ؟ and no question word)")
    # --- audio channel + ending (2026-12-24 extension) ---
    dur = duration(path)
    spans = silence_spans(path)
    onset = None
    tail_silence = 0.0
    if spans is None:
        defects.append("no audio stream: hook has no audio channel")
    else:
        onset = spans[0][1] if spans and spans[0][0] < 0.05 else 0.0
        if onset > 0.35:
            defects.append(f"audio onset at {onset:.2f}s (>0.35s silent lead): "
                           "voice/SFX must land inside the swipe-decision window")
        if spans and dur and spans[-1][1] >= dur - 0.05:
            tail_silence = dur - spans[-1][0]
    # --- beat cadence (2026-12-24 extension): meaning must change
    # every ~2.5s, not only inside the hook; a static stretch or a
    # missing second beat (2-5s) is where viewers leave. ---
    beats, longest_static, second_beat = beat_cadence(path)
    if dur > 6 and second_beat is not None and second_beat < 6:
        defects.append(f"no second beat: visual distance {second_beat} in "
                       "2-5s window -- hook promises, then nothing changes; "
                       "put the reveal/transformation there")
    if longest_static > 3.0:
        defects.append(f"static stretch {longest_static:.1f}s (>3.0s): a "
                       "slideshow segment inside the Reel -- cut it or "
                       "make the meaning change")
    seam = tail_motion = None
    if dur > 2:
        first = ahash_frame(path, 0.05)
        last = ahash_frame(path, max(0.0, dur - 0.1))
        seam = hash_dist(first, last)
        tail_motion = hash_dist(ahash_frame(path, dur - 1.5), last)
        if expect_loop and seam is not None and seam > 14:
            defects.append(f"loop seam distance {seam} (>14): last frame does not "
                           "flow back into the first -- match frames or drop the loop design")
        if tail_motion is not None and tail_motion < 3 and tail_silence > 0.8:
            defects.append(f"dead tail: static last 1.5s + {tail_silence:.1f}s silence "
                           "signals the end early -- cut to the payoff")
    return {"ok": not defects, "defects": defects,
            "metrics": {"first_frame_mean": round(mean, 1),
                        "first_frame_std": round(std, 1),
                        "top_band_std": round(top_std, 1),
                        "bottom_ui_edge_density": round(bottom_edges, 4),
                        "hook_motion_0_2s": motion,
                        "question_words": len(words),
                        "duration_s": round(dur, 2),
                        "audio_onset_s": None if onset is None else round(onset, 2),
                        "tail_silence_s": round(tail_silence, 2),
                        "loop_seam_distance": seam,
                        "tail_motion_1_5s": tail_motion,
                        "beat_times_s": beats,
                        "longest_static_stretch_s": round(longest_static, 1),
                        "second_beat_distance_2_5s": second_beat}}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--question", default="")
    ap.add_argument("--expect-loop", action="store_true")
    a = ap.parse_args()
    r = check(a.video, a.question, expect_loop=a.expect_loop)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["ok"] else 1)
