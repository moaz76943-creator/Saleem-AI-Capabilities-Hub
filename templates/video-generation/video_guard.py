#!/usr/bin/env python3
"""Generated-clip guard (ours, MIT, stdlib+ffmpeg only).

Capability 2+4 of a million-view Reel: the first frame hooks and the
scene meaning changes every ~2s. Open video models (Wan/CogVideoX/
LTX...) are GPU-heavy and untested here, so whatever clip arrives --
generated, stock or programmatic -- must pass pixels before it enters
a Reel: 9:16, enough resolution/fps, a usable scene length, real
motion (not a slideshow), no long freeze, no black head/tail, and any
audio track flagged (generated audio is often music: strip it, the
Reel mix owns sound). It cannot judge beauty, meaning, anatomy or
sharia safety; that stays a human/peer gate.

Usage: python3 video_guard.py clip.mp4 [clip2.mp4 ...]
Exit 1 when any defect is found.
"""
import argparse, json, subprocess, sys

def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams",
                        "-show_format", "-of", "json", path],
                       capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {}

def frame_diffs(path, fps=2, w=54, h=96):
    """Mean abs gray diff between consecutive sampled frames."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path,
                        "-vf", f"fps={fps},scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    size, raw, diffs = w * h, r.stdout, []
    frames = [raw[i:i + size] for i in range(0, len(raw) - size + 1, size)]
    means = [sum(f) / size for f in frames]
    for a, b in zip(frames, frames[1:]):
        diffs.append(sum(abs(x - y) for x, y in zip(a, b)) / size)
    return diffs, means

def filter_events(path, vf, keys):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-vf", vf,
                        "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    events = []
    for line in r.stderr.splitlines():
        for k in keys:
            if k in line:
                try:
                    events.append((k, float(line.rsplit(":", 1)[-1])))
                except ValueError:
                    pass
    return events

def check_one(path):
    defects, warnings = [], []
    info = probe(path)
    streams = info.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = [s for s in streams if s.get("codec_type") == "audio"]
    if not video:
        return {"path": path, "ok": False,
                "defects": [f"{path}: no readable video stream"],
                "warnings": []}
    w, h = int(video.get("width", 0)), int(video.get("height", 0))
    try:
        num, den = video.get("avg_frame_rate", "0/1").split("/")
        fps = float(num) / float(den) if float(den) else 0.0
    except Exception:
        fps = 0.0
    duration = float(info.get("format", {}).get("duration", 0) or 0)
    if w and h and abs(w / h - 9 / 16) > 0.03:
        defects.append(f"{path}: aspect {w}x{h} is not 9:16 -- regenerate "
                       "vertical, do not crop the subject away")
    if w < 540:
        defects.append(f"{path}: width {w} < 540 -- will upscale-blur on a phone")
    elif w < 1080:
        warnings.append(f"{path}: width {w} < 1080 (usable, not full HD)")
    if fps and fps < 16:
        defects.append(f"{path}: {fps:.0f}fps -- choppy, below scene use")
    elif fps and fps < 24:
        warnings.append(f"{path}: {fps:.0f}fps -- conform to 30fps timeline")
    if duration < 2.0:
        defects.append(f"{path}: {duration:.1f}s -- too short for one scene beat")
    elif duration > 15.0:
        warnings.append(f"{path}: {duration:.1f}s -- cut to the beat, "
                        "meaning must change every ~2s")
    if audio:
        warnings.append(f"{path}: audio track present -- generated audio is "
                        "often music; strip it, the Reel mix owns sound")
    diffs, means = frame_diffs(path)
    if means:
        if max(means) < 18:
            defects.append(f"{path}: near-black clip (mean {max(means):.1f})")
        if min(means) > 242:
            defects.append(f"{path}: blown-out white clip (mean {min(means):.1f})")
    if diffs:
        if max(diffs) < 1.5:
            defects.append(f"{path}: static clip (max frame diff "
                           f"{max(diffs):.2f}) -- slideshow, not a scene")
        elif sum(1 for d in diffs if d < 0.3) > 0.6 * len(diffs):
            defects.append(f"{path}: mostly frozen ({sum(1 for d in diffs if d < 0.3)}"
                           f"/{len(diffs)} sampled steps still) -- regenerate")
        if diffs[0] < 0.3 and duration >= 2.0:
            warnings.append(f"{path}: first sampled step still -- hook frame "
                            "should already move")
    freezes = [v for k, v in filter_events(
        path, "scale=270:-2,freezedetect=n=0.003:d=2.5", ["freeze_duration"])]
    if freezes:
        defects.append(f"{path}: freeze of {max(freezes):.1f}s -- a held frame "
                       "kills retention; cut or regenerate")
    blacks = [v for k, v in filter_events(
        path, "scale=270:-2,blackdetect=d=0.5:pix_th=0.10", ["black_duration"])]
    if blacks:
        defects.append(f"{path}: black segment {max(blacks):.1f}s -- trim "
                       "the black head/tail before assembly")
    return {"path": path, "ok": not defects, "defects": defects,
            "warnings": warnings, "width": w, "height": h,
            "fps": round(fps, 1), "duration_s": round(duration, 2),
            "audio_tracks": len(audio),
            "max_frame_diff": round(max(diffs), 2) if diffs else None}

def check(paths):
    clips = [check_one(p) for p in paths]
    return {"ok": all(c["ok"] for c in clips),
            "defects": [d for c in clips for d in c["defects"]],
            "warnings": [w for c in clips for w in c["warnings"]],
            "clips": clips}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+")
    a = ap.parse_args()
    result = check(a.clips)
    print(json.dumps(result, ensure_ascii=False, indent=1))
    sys.exit(0 if result["ok"] else 1)
