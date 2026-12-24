#!/usr/bin/env python3
"""A/V drift guard for multi-clip xfade assembly (stdlib+ffprobe, MIT, ours).

Gap (ark-director ffmpeg-scene-transitions lesson, verified 2026-12-24):
generated/AAC clips often carry audio slightly shorter than video
(~90ms per 30s). xfade walks the video timeline while acrossfade walks
the audio timeline, so sentence/caption sync drifts a little more at
every boundary even when cut_guard's plan timings are perfect.
Fix: pad each clip's audio to its exact video duration before joining:
  [i:a]apad=whole_dur=<video_dur>[ai]   and settb=AVTB on video branches.
This guard probes real clips before assembly and fails closed when any
per-clip |audio-video| or the cumulative drift exceeds one frame-ish
tolerance (default 0.04s), printing the exact apad remedy per clip.
Exit 1 on defect. No music involved; sync only."""
import argparse, json, subprocess, sys

def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,duration", "-of", "json", path],
        capture_output=True, text=True, check=True).stdout
    durs = {}
    for s in json.loads(out)["streams"]:
        if "duration" in s:
            durs[s["codec_type"]] = float(s["duration"])
    return durs.get("video"), durs.get("audio")

def check(clips, tol=0.04):
    rows, defects, cum = [], [], 0.0
    for p in clips:
        v, a = probe(p)
        if v is None or a is None:
            defects.append(f"{p}: missing video or audio stream (v={v} a={a})")
            continue
        drift = a - v
        cum += drift
        rows.append({"clip": p, "video": round(v, 3), "audio": round(a, 3),
                     "drift_s": round(drift, 3),
                     "remedy": f"apad=whole_dur={v:.3f}" if drift < -tol else None})
        if abs(drift) > tol:
            defects.append(f"{p}: audio-video drift {drift:+.3f}s (tol {tol}s); "
                           f"pad with apad=whole_dur={v:.3f} before acrossfade")
    if abs(cum) > tol and not defects:
        defects.append(f"cumulative drift {cum:+.3f}s across {len(clips)} clips")
    return {"pass": not defects, "cumulative_drift_s": round(cum, 3),
            "clips": rows, "defects": defects}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--tol", type=float, default=0.04)
    a = ap.parse_args()
    r = check(a.clips, a.tol)
    print(json.dumps(r, ensure_ascii=False))
    return 0 if r["pass"] else 1

if __name__ == "__main__":
    sys.exit(main())
