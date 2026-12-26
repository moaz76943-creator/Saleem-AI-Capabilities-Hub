# Critique cycle 2026-12-26 15:44 — white-segment hard cap

Capability served: 5 (retention measurement/repair) + 4 (scene meaning change).
Question: what do I need to make a million-view Reel? A gate that never
ranks a blank flash-card variant above a clean one.

## Gap (measured before)
honey-golden-v2.mp4 (25.81s) critique score_proxy 85.
Same file with 3.0s of white spliced at 10s (audio untouched):
score 65, no score_caps, defects = freeze/static from 10s + silences.
Mirror image of the black hole fixed at 15:26; only a generic freeze
defect, so simulate could rank it above a clean variant with several
minor defects. (Letterbox probe same cycle: 1080x608-in-1920 scored 5
with caps already — not a passing gap, no new gate added for it.)

## Fix
`white_segment_verdict(means)` in scripts/reels_critique.py: run of >=4
samples (2s at 0.5s step) with mean >243 = defect + hard cap 40 via
score_caps (reaches maker_gate/simulate). Opening white run stays owned
by the uniform-first-frame cap 20; a brief 1s fade-through-white and a
bright 240-mean scene pass. Wired into critique() as `white_segments`.

## After (same files)
- White-spliced: 65 -> 40, cap "white segment", segment {from 10.0s, 3.0s} exact.
- Clean original: 85 unchanged, white_segments empty (max sample mean 98.9).
- Locked by tests CritiqueWhiteSegment (planted/clean/opening/fade/bright).
- Limit: calibrated on one real Reel + planted splice; near-white
  blown-out scenes (mean 230-243) intentionally pass.

## Simulation
simulate.py 1 round workers=2: 16 trials in 47.1s, best proxy variant
(motion+scene_change, hook 0, silence 0) score 40 capped by repeated
shot on the synthetic proxy — current ffmpeg line stays primary, no
production claim.

## Pending resolved before adding
archivebox -> EXPERIMENTAL unscored: live web audit only, no code
executed (29,261 stars, MIT, pushed 2026-12-26, v0.9.77 2026-10-27).
Heavy browser-driven stack unmeasured here; snapshots also go to
archive.org by default, so local-only mode must be proven before any
private page; logged-in capture risks session data in snapshots.
Manual save + trafilatura stays primary. Excellent tool, kept not
removed for non-use. under_review 36 -> 35. audar-tts stays on the
human-listening gate.

## Live search
Web/GitHub critique-QC search: video-qc-mcp and shortform-qc already
documented/tested in registry (shortform-qc TESTED 78, video-qc-mcp
documented secondary 2026-12-24); render-qc skill and video-spec-check
cover subsets our gate already beats (black/white/repeat/stepped/
segment-loudness). No addition; duplicate compared, current method wider.
