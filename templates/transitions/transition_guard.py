#!/usr/bin/env python3
"""Transition guard for the rendered file (stdlib+ffmpeg, MIT, ours).

cut_guard checks the timing plan; av_drift_guard checks clip sync.
Neither sees the final pixels: an xfade/dip that passes through black,
or a render gap of black frames mid-Reel, reaches the viewer as a
dead blink and kills the beat (capability 4: meaning changes, never
darkness). This samples mean luma at 10fps and fails closed on any
near-black run >=0.3s away from the head/tail, classifying short
bright->black->bright runs as dip-to-black transitions.
Legit dark scenes read above near-black (mean>14); pure black mid-Reel
is a defect under our production rules. No music involved.
Exit 1 on defect. Human viewing remains final judge of beauty."""
import argparse, json, subprocess, sys

FPS = 10
BLACK = 14.0      # mean luma below this is near-pure-black
MIN_RUN = 3       # samples at 10fps = 0.3s
EDGE = 3          # ignore first/last 0.3s (head/tail owned by other guards)

def sample(path):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vf",
           f"fps={FPS},scale=54:96,format=gray", "-f", "rawvideo", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    n = 54 * 96
    return [sum(raw[i:i+n]) / n for i in range(0, len(raw) - n + 1, n)]

def analyze(means, fps=FPS):
    defects, i, n = [], EDGE, len(means)
    while i < n - EDGE:
        if means[i] < BLACK:
            j = i
            while j < n and means[j] < BLACK:
                j += 1
            run = j - i
            if run >= MIN_RUN:
                before = means[max(0, i-5):i]
                after = means[j:j+5]
                dip = (run < 1.2 * fps and before and after
                       and sum(before)/len(before) > 55
                       and sum(after)/len(after) > 55)
                kind = "dip-to-black transition" if dip else "black frames"
                defects.append(f"{kind} {i/fps:.1f}-{j/fps:.1f}s "
                               f"({run/fps:.1f}s near-black mid-Reel)")
            i = j
        else:
            i += 1
    return defects

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video"); a = ap.parse_args()
    means = sample(a.video)
    defects = analyze(means)
    print(json.dumps({"video": a.video, "samples": len(means),
                      "min_luma": round(min(means), 1) if means else None,
                      "pass": not defects, "defects": defects},
                     ensure_ascii=False))
    sys.exit(1 if defects else 0)

if __name__ == "__main__":
    main()
