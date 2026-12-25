#!/usr/bin/env python3
"""Acceptance gate for ANY viral-reels maker output (2026-12-23).
No maker guarantees virality; its output passes only if measured:
vertical, hook visual change in 0-2s, no dead zone >3.5s, semantic
change density, no freeze, no silence >0.22s, loudness -14 LUFS.
Proxy metrics only - real retention decides. Usage:
  python3 maker_gate.py reel.mp4 [--proxy]  # exit 0 PASS, 1 REJECT"""
import argparse, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "scripts"))
from reels_critique import critique

def verdict(c, proxy=False):
    fails = []
    if not c.get("duration_s"): fails.append("unreadable input")
    if c.get("width") and c["width"] >= c["height"]: fails.append("not vertical")
    # 2026-12-25: "vertical" alone PASSed a 720x900 (4:5) maker output,
    # a 360x640 low-res master and a 12fps render -- all measured PASS
    # before this fix. A Reel maker must deliver 9:16; production also
    # needs >=720 wide and >=24fps (1080x1920@30 is the target, 720p is
    # the usable floor). Proxy samples keep the aspect rule (a proxy of
    # the wrong shape proves nothing) but waive resolution/fps.
    w,h = c.get("width"), c.get("height")
    if w and h and abs(w/h - 9/16) > 0.02:
        fails.append(f"aspect {w}x{h} is not 9:16")
    if not proxy and w and w < 720:
        fails.append(f"width {w} < 720 (low-res master; render 1080x1920)")
    fps = c.get("fps")
    if not proxy and fps is not None and fps < 24:
        fails.append(f"fps {fps} < 24 (choppy maker render)")
    if not proxy and c.get("duration_s", 0) < 25: fails.append("duration<25s")
    if c.get("hook_motion_0_2s", 0) < 6: fails.append(f"static hook ({c.get('hook_motion_0_2s')}<6)")
    if c.get("dead_zones_s"): fails.append(f"dead zones {c['dead_zones_s']}")
    need = max(1, int(c.get("duration_s", 0) // 4))
    if c.get("duration_s", 0) >= 6 and len(c.get("semantic_changes_s", [])) < need:
        fails.append(f"semantic changes {len(c.get('semantic_changes_s', []))}<{need}")
    if c.get("freeze_starts_s"): fails.append(f"freeze at {c['freeze_starts_s']}")
    if c.get("silences_over_0_22s"): fails.append(f"{c['silences_over_0_22s']} silences>0.22s")
    lu = c.get("loudness_lufs")
    if lu is None or abs(lu + 14) > 1.5: fails.append(f"loudness {lu} != -14 LUFS")
    # 2026-12-25: critique learned silent/clipping/black-hook defects, but
    # this gate still PASSed all three planted cases (it never read the
    # new fields). A maker output with any of them is a hard REJECT.
    if c.get("has_audio") is False: fails.append("no audio stream (silent Reel)")
    ffm = c.get("first_frame_mean")
    if ffm is not None and ffm < 12: fails.append(f"black/near-black first frame (mean {ffm}/255)")
    tp = c.get("true_peak_dbtp")
    if tp is not None and tp > -1.0: fails.append(f"true peak {tp} dBTP > -1.0 (clipping risk)")
    # 2026-12-25: critique learned burned-caption OCR + hard score caps,
    # but this gate PASSed a merged-caption output and a capped output
    # because it only echoed defects as repairs. Any critique defect is
    # a hard REJECT here (proxy samples exempt only the duration defect,
    # which the gate itself already waives with --proxy).
    for d in c.get("defects", []):
        text = d.get("defect", "") if isinstance(d, dict) else str(d)
        if proxy and text.startswith("duration<25s"): continue
        if text and text not in fails: fails.append(text)
    for cap in c.get("score_caps", []):
        fails.append(f"score cap {cap.get('cap')}: {cap.get('reason')}")
    return {"verdict": "PASS" if not fails else "REJECT", "fails": fails,
            "repairs": [d["repair"] for d in c.get("defects", [])]}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--proxy", action="store_true")
    ap.add_argument("--expect-caption", help="script line burned at --caption-at (OCR-checked)")
    ap.add_argument("--caption-at", type=float); ap.add_argument("--tessdata")
    a = ap.parse_args()
    v = verdict(critique(a.video, expect_caption=a.expect_caption,
                         caption_at=a.caption_at, tessdata=a.tessdata), a.proxy)
    print(json.dumps(v, ensure_ascii=False, indent=1)); sys.exit(0 if v["verdict"] == "PASS" else 1)
