# Maker gate + Lucide — 2026-12-23 (viral-reels-makers cycle)
Proxy 540x960/12s, critique-measured, no virality claim:
- Slideshow (static + zoompan): REJECT — dead zone 0-12s, semantic changes 0<3.
- Hue-rotation variant: REJECT — grayscale aHash blind to hue-only change (documented limit; colour must pair with luminance/layout change).
- Layered reveals every 2s, static between: REJECT — freeze only (hook/dead-zone/semantic/loudness pass).
- Layered reveals + crop pan: PASS (exit 0).
Gate: templates/viral-reels-makers/maker_gate.py (ffmpeg+stdlib).
Lucide isolated: npm pack lucide-static@1.96.0 (24.5s, 8.4MB tgz), 2537 icons avg 484B max 1112B, 200/200 XML-valid, ISC LICENSE in package. No SVG renderer in VM. TESTED 78.
