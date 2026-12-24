# SFX guard stereo/24-bit + Kenney UI Audio resolution — 2026-12-24 21:26 cycle (sfx-clean)

Capability served: 4+2 (meaning-change beat marked by a clean hit that
never competes with Arabic pronunciation and never reads as music).
Gap: sfx_guard read only 8/16-bit wav and averaged stereo channels, so
24-bit SFX-pack files crashed it and anti-phase stereo (cancels on a
mono phone speaker) passed silently.

## sfx_guard.py upgrade (ours, stdlib, MIT)
- Reads 8/16/24/32-bit PCM wav; 24-bit decode verified exact
  (0.5/-0.5/0.25 round-trip).
- Stereo checks: correlation < -0.5 = anti-phase defect;
  one silent channel = defect.
- Simulation: 60 clean mono/stereo clicks/noise/whoosh across
  8/16/24/32-bit, 0 false positives (first generator decayed too
  fast and truly left >40% tail silence in 20/60 — generator fixed
  before judging, guard unchanged). Planted anti-phase and
  one-silent detected at 16 and 24-bit; 24-bit clipping/hot detected.
Limit: synthetic; human ear still judges "reads as music".
Next: run on a real Reel SFX stem before scheduling.

## kenney-ui-audio resolved TESTED_NARROW 76 (pending 63->62)
Mirror tarball Calinou/kenney-ui-audio (sha256
917c61ff26e8f4f5d5d51d8a65e33f2f83db9b368e781726345220b15edc1697),
LICENSE.txt inside: CC0, "personal and commercial projects", credit
optional. 51 stereo 44.1kHz 16-bit wavs, 0.035-0.512s.
- As-is vs sfx_guard: only 1/51 passes — peaks -5.5..0 dBFS (too hot
  under voice), switch*.wav head silence up to 141ms, tail silence.
- After trim head/tail + normalize peak to -12 dBFS: 51/51 pass.
Verdict: excellent CC0 click/switch source, never place raw; UI
clicks only, no cinematic whoosh (make_sfx/sonniss stay for that).
No audio files committed to this repo; download + verify LICENSE.txt.

## Discovery
github_stars sfx-clean: earshot (registered UNDER_REVIEW, provenance
audit still owed), Godot template / Imagination Studio (off-domain),
uisfx (waitlist, duplicate of kenney/jsfxr class, no slot). No add.
daily_top_tools already refreshed today; nothing exceptional for SFX.
