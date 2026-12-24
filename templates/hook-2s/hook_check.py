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

def check(path, question=""):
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
    return {"ok": not defects, "defects": defects,
            "metrics": {"first_frame_mean": round(mean, 1),
                        "first_frame_std": round(std, 1),
                        "top_band_std": round(top_std, 1),
                        "bottom_ui_edge_density": round(bottom_edges, 4),
                        "hook_motion_0_2s": motion,
                        "question_words": len(words)}}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--question", default="")
    a = ap.parse_args()
    r = check(a.video, a.question)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["ok"] else 1)
