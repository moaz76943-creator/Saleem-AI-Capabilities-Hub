#!/usr/bin/env python3
"""Generated-image set guard (ours, MIT, stdlib+ffmpeg only).

Capability 2+4 of a million-view Reel: the hook frame is understood
instantly and each scene changes meaning. Before any generated image
enters a Reel this checks what pixels prove -- 9:16 shape, enough
resolution, not blank/black/blown, not blurred flat, bottom UI zone
not busy, and the set holds >=6 genuinely different images (a repeated
image is a slideshow, not a scene change). It cannot judge beauty,
meaning, anatomy or sharia safety; that stays a human/peer gate.

Usage: python3 image_guard.py img1.png img2.png ... [--min 6]
Exit 1 when any defect is found.
"""
import argparse, hashlib, json, math, subprocess, sys

def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                        "-show_entries", "stream=width,height", "-of", "csv=p=0",
                        path], capture_output=True, text=True)
    try:
        w, h = r.stdout.strip().split(",")[:2]
        return int(w), int(h)
    except Exception:
        return 0, 0

def gray(path, w=108, h=192):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-frames:v", "1",
                        "-vf", f"scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    return r.stdout[:w * h], w, h

def stats(px):
    m = sum(px) / len(px)
    return m, math.sqrt(sum((p - m) ** 2 for p in px) / len(px))

def edge_density(px, w, h, y0=0.0, y1=1.0):
    n = hits = 0
    for y in range(int(h * y0), int(h * y1)):
        row = px[y * w:(y + 1) * w]
        for a, b in zip(row, row[1:]):
            n += 1
            if abs(a - b) > 40:
                hits += 1
    return hits / n if n else 0.0

def ahash(px, w, h):
    """8x8 average hash of the 108x192 gray frame."""
    bits = 0
    cells = []
    for gy in range(8):
        for gx in range(8):
            vals = [px[y * w + x] for y in range(gy * h // 8, (gy + 1) * h // 8)
                    for x in range(gx * w // 8, (gx + 1) * w // 8)]
            cells.append(sum(vals) / len(vals))
    mean = sum(cells) / 64
    for i, c in enumerate(cells):
        if c > mean:
            bits |= 1 << i
    return bits

def check(paths, minimum=6):
    defects, warnings, images, hashes = [], [], [], []
    if len(paths) < minimum:
        defects.append(f"only {len(paths)} images < {minimum}: a Reel needs "
                       f">={minimum} distinct generated scenes")
    seen_files = {}
    for path in paths:
        w, h = probe(path)
        px, gw, gh = gray(path)
        if not w or len(px) < gw * gh:
            defects.append(f"{path}: unreadable image")
            continue
        try:
            digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
        except OSError:
            digest = ""
        if digest and digest in seen_files:
            defects.append(f"{path}: identical file to {seen_files[digest]} "
                           "(repeated scene = slideshow)")
        seen_files[digest] = path
        mean, std = stats(px)
        edges = edge_density(px, gw, gh)
        bottom = edge_density(px, gw, gh, 0.84, 1.0)
        aspect = w / h
        if abs(aspect - 9 / 16) > 0.03:
            defects.append(f"{path}: aspect {w}x{h} is not 9:16 -- regenerate "
                           "vertical, do not crop the subject away")
        if w < 540:
            defects.append(f"{path}: width {w} < 540 -- will upscale-blur on a phone")
        elif w < 1080:
            warnings.append(f"{path}: width {w} < 1080 (usable, not full HD)")
        if std < 8:
            defects.append(f"{path}: blank/flat image (std {std:.1f})")
        if mean < 18:
            defects.append(f"{path}: near-black image (mean {mean:.1f})")
        if mean > 242 and std < 25:
            defects.append(f"{path}: blown-out white image (mean {mean:.1f})")
        if std >= 8 and edges < 0.0015:
            defects.append(f"{path}: no sharp detail (edge density {edges:.4f}) "
                           "-- blurred or empty gradient, regenerate")
        if bottom > 0.025:
            defects.append(f"{path}: busy bottom 16% (UI zone) -- platform "
                           "caption/buttons will cover it")
        hashes.append((path, ahash(px, gw, gh)))
        images.append({"path": path, "width": w, "height": h,
                       "mean": round(mean, 1), "std": round(std, 1),
                       "edge_density": round(edges, 4),
                       "bottom_ui_edge_density": round(bottom, 4)})
    for i in range(len(hashes)):
        for j in range(i + 1, len(hashes)):
            dist = bin(hashes[i][1] ^ hashes[j][1]).count("1")
            if dist <= 4:
                defects.append(f"{hashes[i][0]} ~ {hashes[j][0]}: near-duplicate "
                               f"scenes (aHash distance {dist}) -- scene meaning "
                               "must change, not repeat")
    return {"ok": not defects, "defects": defects, "warnings": warnings,
            "images": images}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("images", nargs="+")
    ap.add_argument("--min", type=int, default=6)
    a = ap.parse_args()
    r = check(a.images, a.min)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["ok"] else 1)
