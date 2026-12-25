# Clean SFX sfx-kit resolved — 2026-12-25 03:44 cycle (sfx-clean)

Live search head-to-head vs registered stack (our make_sfx 6 sounds +
sfx_guard TESTED 80, Kenney UI CC0 TESTED_NARROW 76, Sonniss 74, jsfxr 66,
earshot UNDER_REVIEW). New leads documented, not added (cap 59,
resolve-before-add): foley 0.0.172 (PyPI MIT facade over paid/API backends
+ pyfxr game cues — narrower, funnel risk), soundza/soundkit (225 CC0 +
25 CC0 music beds, Remotion/shadcn route, no pinned artifact tested),
ChrisWu132/video-sound-effects (MIT/CC0 claimed, repo license undeclared
per index — license gate), whaleyxbt/claude-motion sfx (MIT stdlib synth,
same class as make_sfx, chime/riser/pad music-adjacent). None beats the
incumbent on evidence; the resolvable candidate was sfx-kit itself
(waitlist card, audio untested since 2026-12-24 clone refusal).

## sfx-kit selective test (wyzowl/sfx-kit, CC0-1.0, 320 sounds)
7 files downloaded selectively (whoosh x2 stereo, pop x2, stretch,
inflate, paper-slide; 48kHz/24-bit), no code executed:
- sha256 vs sounds.json manifest: 7/7 match (provenance verified).
- sfx_guard raw: 6/7 pass; transform-inflate FAIL (0.89s > 0.8s
  sustained/music-read risk).
- Peaks raw -7.6..-18.0 dBFS (pop-small-in -7.6 hotter than our -12
  ceiling, competes with voice); RMS -22.5..-34.2.
- Sync metadata semantics split: whoosh sync.at = peak (0.096 vs measured
  peak 0.095s; 0.229 vs 0.222s — accurate), but transform/foley sync.at
  ~0 = start-aligned while peak lands 0.26-0.48s later. Blind
  moment-minus-sync placement misplaces transforms by up to ~0.48s.
- Repair path (peak-normalize -12 dBFS + cap 0.75s + 0.1s fade):
  7/7 guard pass, peaks -12.0 (stereo whoosh -13.9/-12.7 after mono
  measure). pitch_strength pops/stretch 0.70-0.87 — tonal-ish, human
  ear still final judge on music-read.
- Wider than ours where it matters: phenomenon sounds we lack
  (stretch/inflate/paper-slide/bubble-pop) + stereo whoosh variants;
  ours remain primary for deterministic seeded transition takes.

Verdict: sfx-kit TESTED_NARROW 78 (above Kenney 76: 6/7 raw pass vs
1/51, sync metadata, phenomenon coverage; below sfx_guard 80).
Rules: selective categories only (whooshes/pops/swishes/foley/
shape-changes; never tones/logo-stings/celebration/notifications/
shimmers — tuned = music risk), mandatory peak-normalize -12 + guard
per file, peak-align whoosh/pop, start-align transforms/foley,
sha256 check against sounds.json before use. Registry 288.
