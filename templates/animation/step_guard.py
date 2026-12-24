#!/usr/bin/env python3
"""Stepped-animation guard for rendered Reels (ours, MIT, stdlib+ffmpeg).

Capability 4 (meaning changes smoothly, 3D animated-film quality) has a
failure mode the pulse/motion guards miss: a 30 fps container whose
animation only updates every 4-5 frames (cheap render / frame-duplicated
AI clip). Freeze guards need >=0.3 s holds, so 0.13 s holds pass while
the motion visibly steps. This samples grayscale frames at native fps
(capped 30) and flags repeated hold-then-jump cycles:
  * defect: median hold run >=3 held frames between jumps (effective
    animation rate <=7.5 fps at 30 fps), >=8 cycles covering >=40% of
    the clip
  * warning: median hold run ==2 (10 fps stepped)
Animation on twos (15 fps, hold run 1) and a fully static scene (no
jumps -- other guards own that) pass. Limits: global frame diffs only;
a small smoothly-moving element over a static background can hide the
stepping, and intentional stop-motion style will be flagged by design.
Human viewing stays final. No music ever in production using this.

Usage: python3 step_guard.py reel.mp4 [reel2.mp4 ...]
Exit 1 when a defect is found.
"""
import argparse, json, statistics, subprocess, sys

W, H = 54, 96
# Thresholds are relative to the clip's own motion scale (p95 diff):
# an absolute jump threshold missed real stepped clips whose motion is
# subtle (gradients jump diff 0.08 vs smooth 0.13/frame, measured).
HELD_FRAC = 0.20   # diff <= 20% of p95 = same frame held
JUMP_FRAC = 0.60   # diff >= 60% of p95 = animation update
STATIC_P95 = 0.05  # below this the clip is essentially static


def probe_fps(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=r_frame_rate,avg_frame_rate",
         "-of", "json", path], capture_output=True, text=True)
    try:
        s = json.loads(r.stdout)["streams"][0]
        for k in ("avg_frame_rate", "r_frame_rate"):
            num, _, den = s.get(k, "0/1").partition("/")
            if float(den or 1) and float(num) > 0:
                return min(30.0, float(num) / float(den or 1))
    except Exception:
        pass
    return 30.0


def sample_diffs(path, fps):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vf",
         f"fps={fps:g},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
        capture_output=True)
    size = W * H
    frames = [r.stdout[i:i + size]
              for i in range(0, len(r.stdout) - size + 1, size)]
    return [sum(abs(x - y) for x, y in zip(a, b)) / size
            for a, b in zip(frames, frames[1:])]


def analyze(diffs, fps=30.0):
    defects, warnings = [], []
    if not diffs:
        return {"defects": ["no frames sampled"], "warnings": [],
                "cycles": 0, "coverage": 0, "median_hold_frames": 0,
                "effective_fps": None, "container_fps": fps,
                "frames_sampled": 1}
    scale = sorted(diffs)[min(len(diffs) - 1, int(0.95 * len(diffs)))]
    held, jump = HELD_FRAC * scale, JUMP_FRAC * scale
    # hold runs: consecutive held diffs terminated by a jump
    runs, run = [], 0
    for d in diffs if scale >= STATIC_P95 else []:
        if d <= held:
            run += 1
        elif d >= jump:
            if run:
                runs.append(run)
            run = 0
        else:
            run = 0  # small real motion breaks a hold pattern
    stepped = [r for r in runs if r >= 2]
    cycles = len(stepped)
    coverage = (sum(r + 1 for r in stepped) / len(diffs)) if diffs else 0
    median_hold = statistics.median(stepped) if stepped else 0
    eff_fps = round(fps / (median_hold + 1), 1) if median_hold else None
    if cycles >= 8 and coverage >= 0.40 and median_hold >= 3:
        defects.append(
            f"stepped animation: {cycles} hold-jump cycles, median hold "
            f"{median_hold:g} frames = effective {eff_fps} fps in a "
            f"{fps:g} fps container over {coverage:.0%} of the clip -- "
            "re-render at full frame rate, do not duplicate frames")
    elif cycles >= 8 and coverage >= 0.40 and median_hold == 2:
        warnings.append(
            f"stepped animation at effective {eff_fps} fps "
            f"({cycles} cycles, {coverage:.0%} coverage): acceptable "
            "only as a deliberate style, not film-quality motion")
    return {"defects": defects, "warnings": warnings,
            "cycles": cycles, "coverage": round(coverage, 3),
            "median_hold_frames": median_hold, "effective_fps": eff_fps,
            "container_fps": fps, "frames_sampled": len(diffs) + 1}


def check(path):
    fps = probe_fps(path)
    return {"file": path, **analyze(sample_diffs(path, fps), fps)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("videos", nargs="+")
    a = ap.parse_args()
    results = [check(v) for v in a.videos]
    print(json.dumps(results, ensure_ascii=False, indent=1))
    sys.exit(1 if any(r["defects"] for r in results) else 0)


if __name__ == "__main__":
    main()
