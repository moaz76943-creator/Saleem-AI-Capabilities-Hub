#!/usr/bin/env python3
"""Frame-quality guard (ours, MIT, stdlib+ffmpeg only).

Measured 2026-12-24 (benchmarks/RESULTS-2026-12-24-frame-guard.md): a soft,
upscaled or over-compressed Reel passed every earlier guard (width was the
only sharpness proxy), and white captions over a bright scene were never
measured against the actual pixels. This guard samples the rendered file:

- blur: ffmpeg blurdetect (Marziliano no-reference blur, FFmpeg >=5.1) at
  native resolution -- the score is scale-dependent, never downscale first.
  Sharp samples read 4.4-5.0, gblur sigma2/upscale-from-270 read 8.5-8.7,
  sigma5 reads 12.9. Defect: median >7 or >30% of sampled frames >7.
  NaN (no Canny edges at all) = blank/flat frame defect.
- block: ffmpeg blockdetect; CRF45 read 51.7 vs sharp 2-26 (flat diagram
  reads 26, so the defect line is >40, warning >32).
- caption contrast: WCAG ratio of the caption text colour against the
  worst cell of the caption band (y 68-80%, 6x2 cells), not the frame
  average. Large bold captions: defect <3.0, warning <4.5. With --outline,
  the edge counts when text-vs-outline >=4.5 and either outline or text
  contrasts >=3.0 with the worst cell.

Limits: grain/noise masks blur (grain sample read blur 3.1, sharper than
sharp) -- human/peer eye still gates beauty; busy texture at equal ratio
reads worse than flat. Laplacian variance was tested and rejected as the
gate: sharp smooth-shaded spheres read 19.1, below blurred detail (33.4).

Usage: python3 frame_guard.py reel.mp4 [--text ffffff] [--outline 000000]
Exit 1 when any defect is found. JSON on stdout.
"""
import argparse, json, math, statistics, subprocess, sys

def blur_block(path, fps=2):
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-vf",
                        f"fps={fps},blurdetect,blockdetect,metadata=print",
                        "-an", "-f", "null", "-"],
                       capture_output=True, text=True)
    blur, block = [], []
    for line in r.stderr.splitlines():
        if "lavfi.blur=" in line:
            blur.append(float(line.rsplit("=", 1)[-1]))
        elif "lavfi.block=" in line:
            block.append(float(line.rsplit("=", 1)[-1]))
    return blur, block

def gray_frames(path, w=540, h=960, fps=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                        f"fps={fps},scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    size = w * h
    return [r.stdout[i:i + size]
            for i in range(0, len(r.stdout) - size + 1, size)], w, h

def rel_lum(gray255):
    c = max(0.0, min(255.0, gray255)) / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def ratio(a, b):
    la, lb = rel_lum(a), rel_lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)

def hex_gray(hx):
    hx = hx.lstrip("#")
    r, g, b = (int(hx[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def caption_worst(frames, w, h):
    """Worst-cell mean gray in the caption band across sampled frames."""
    y0, y1 = int(h * 0.68), int(h * 0.80)
    cell_means = []
    for frame in frames:
        for r in range(2):
            for c in range(6):
                xa, xb = c * w // 6, (c + 1) * w // 6
                ya = y0 + r * (y1 - y0) // 2
                yb = y0 + (r + 1) * (y1 - y0) // 2
                s = n = 0
                for y in range(ya, yb, 4):
                    row = frame[y * w + xa:y * w + xb:4]
                    s += sum(row); n += len(row)
                if n:
                    cell_means.append(s / n)
    return cell_means

def check(path, text_hex, outline_hex):
    defects, warnings, metrics = [], [], {}
    blur, block = blur_block(path)
    finite = [b for b in blur if math.isfinite(b)]
    if not blur:
        defects.append(f"{path}: no frames sampled -- unreadable video?")
    elif not finite:
        defects.append(f"{path}: blurdetect NaN on every frame -- blank/flat, "
                       "no edges for the eye to read")
    else:
        med = statistics.median(finite)
        soft_frac = sum(1 for b in finite if b > 7) / len(finite)
        metrics.update(blur_median=round(med, 2),
                       blur_soft_frac=round(soft_frac, 2),
                       frames_sampled=len(finite))
        if med > 7 or soft_frac > 0.30:
            defects.append(f"{path}: soft frames (blurdetect median {med:.1f}, "
                           f"{soft_frac:.0%} >7; sharp reads 4.4-5.0) -- "
                           "re-render sharp, do not upscale/sharpen-blur")
        elif med > 6:
            warnings.append(f"{path}: borderline soft (blurdetect {med:.1f})")
    if block:
        bmed = statistics.median([b for b in block if math.isfinite(b)] or [0])
        metrics["block_median"] = round(bmed, 2)
        if bmed > 40:
            defects.append(f"{path}: compression blocking (blockdetect "
                           f"{bmed:.1f} >40; CRF45 sample 51.7) -- "
                           "re-encode at sane CRF/bitrate")
        elif bmed > 32:
            warnings.append(f"{path}: blockdetect {bmed:.1f} -- check encode")
    frames, w, h = gray_frames(path)
    if frames:
        text = hex_gray(text_hex)
        cells = caption_worst(frames, w, h)
        worst_ratio = min(ratio(text, c) for c in cells)
        metrics["caption_worst_ratio"] = round(worst_ratio, 2)
        if outline_hex:
            outline = hex_gray(outline_hex)
            edge = ratio(text, outline)
            # per cell, an edge exists if text OR outline contrasts with it
            surround = min(max(ratio(text, c), ratio(outline, c))
                           for c in cells)
            metrics.update(caption_outline_edge=round(edge, 2),
                           caption_surround_ratio=round(surround, 2))
            if edge < 4.5 or surround < 3.0:
                defects.append(f"{path}: caption outline does not hold "
                               f"(text/outline {edge:.2f}, surround "
                               f"{surround:.2f}; need 4.5 and 3.0) -- "
                               "thicker dark outline or backdrop panel")
        elif worst_ratio < 3.0:
            defects.append(f"{path}: caption text vanishes on bright band "
                           f"(worst-cell WCAG {worst_ratio:.2f} <3.0) -- "
                           "add dark outline/backdrop, never hope the "
                           "scene stays dark")
        elif worst_ratio < 4.5:
            warnings.append(f"{path}: caption worst-cell ratio "
                            f"{worst_ratio:.2f} (<4.5, ok only for large "
                            "bold) -- outline recommended")
    return {"path": path, "ok": not defects, "defects": defects,
            "warnings": warnings, "metrics": metrics}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--text", default="ffffff")
    ap.add_argument("--outline", default=None)
    a = ap.parse_args()
    results = [check(p, a.text, a.outline) for p in a.files]
    print(json.dumps(results, ensure_ascii=False, indent=1))
    sys.exit(0 if all(r["ok"] for r in results) else 1)

if __name__ == "__main__":
    main()
