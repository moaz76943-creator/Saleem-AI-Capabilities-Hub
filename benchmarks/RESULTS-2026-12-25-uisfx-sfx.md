# Clean SFX uisfx resolved REJECTED — 2026-12-25 08:14 cycle (sfx-clean)

Waitlist candidate romainsimon/uisfx @9950fe6 (MIT code, CC0-1.0 audio in
`packages/uisfx/sounds`, LICENSE-AUDIO read at source, 12 packs x 78 UI
cues, mp3/ogg only) tested selectively like sfx-kit: 7 non-tonal files
downloaded only, no code executed (cinematic swipe/collapse, organic
drop/snap/drag-start, minimal press, soft expand), decoded 48kHz,
library sfx_guard raw.

## Head-to-head vs incumbent sfx-kit TESTED_NARROW 78 (same guard, 7 files)
- Raw guard pass: uisfx 4/7 vs sfx-kit 6/7. Failures are tail silence
  >40% of file (snap 0.12s, drag-start 0.20s, press 0.06s).
- Peaks: uisfx -6.8..-11.1 dBFS, every file hotter than our -12 ceiling;
  sfx-kit -7.6..-18.0 with only pop-small-in above ceiling.
- pitch_strength: uisfx 0.82-0.91 raw (0.82-0.96 after tail-trim +
  -5dB repair, 7/7 guard pass) vs sfx-kit pops/stretch 0.70-0.87 —
  uisfx reads more tonal/UI-blip, higher music-read risk under the
  no-music rule; human ear would still be final judge.
- Coverage narrower where Reels need it: UI cues only (swipe/press/drop),
  no whoosh variants, no phenomenon/foley (stretch/inflate/paper/bubble)
  that made sfx-kit wider than our make_sfx; no sync metadata; lossy
  ogg/mp3 only vs sfx-kit 48kHz/24-bit WAV + sounds.json sha256 manifest.

Verdict: REJECTED by numbers (duplicate rule: equal-or-worse than the
incumbent on the same sample = reject, not "already have it"). Waitlist
closed; no registry entry, cap unchanged. If a single UI cue is ever
needed, the measured repair is tail-trim (-50dB) + peak-normalize to
-12 dBFS + sfx_guard per file, cue whitelist only (never
success/notification/achievement/level-up class).

## Other live leads, documented no-add
- rudqlsdla/foleykit: MIT code + CC0 rendered sounds, 1000 sounds incl.
  trailer whoosh/hits, -16 LUFS claim; but repo ships no audio files
  (src/scripts only) — test requires executing their renderer or a
  release bundle, a worse access route than sfx-kit selective files.
  Revisit only if a pinned selective-file route appears.
- Robj1925/free-sfx-library: 7,863 files aggregated from 13 sets, ~2GB,
  includes music beds; per-file license chain through an aggregator is
  weaker provenance than original-source CC0 (sfx-kit). No-add.
- RezaParsian/free-sfx-bgm-pack: NOASSERTION license + BGM tracks;
  already rejected class, unchanged.

Registry 292 unchanged; evidence script + downloads in goal hidden_files
reels-tools-research/2026-12-25-0814-sfx/. Next axis: measurement/critique.
