# Clean SFX sync metadata — 2026-12-24 (SFX axis, 17:44)

Live search: GitHub/web. Candidates head-to-head vs registered sfx-clean
(ffmpeg 90, sfx_guard 80, Sonniss GDC 74, jsfxr 66, Kenney UI UNDER_REVIEW):
- wyzowl/sfx-kit (new, created 2026-10-19): 320 original code-synthesized
  SFX, CC0-1.0 verified in repo LICENSE, 48kHz/24-bit WAV, 67MB sounds.
  Wider than Kenney (50 UI only) and far lighter than Sonniss (7.47GB,
  license v2 selective download). Decisive extra: per-sound metadata —
  sync.at (place at moment - sync.at), level.lufs (loudest 150ms,
  BS.1770), under_voiceover_db, avoid_for speech-masking flags.
  Risks: tuned sounds are C-major pentatonic (tones/logo-stings/
  celebration/notifications can read as music — excluded for us);
  young repo (v1.0.0, commit 2026-10-20). Audio NOT tested: the clone
  failed the runtime execution-risk check, so no file was played,
  processed or guard-checked. Registered UNDER_REVIEW/unscored
  (catalog/cards/sfx-kit.md); adoption needs Saleem-approved audio test
  + sfx_guard pass per file. No score invented.
- ZzFX (KilledByAPixel, MIT, <1KB JS, 20 params): same retro-synth class
  as jsfxr TESTED 66; no whoosh/pop realism gain, JS-only. REJECTED as
  duplicate-class with no measured superiority path.
- SFXMint CC0 transitions (HF, 2026-12-20): 24 clips but 2-4s durations
  (our guard caps 0.8s), provenance one step removed. REJECTED vs sfx-kit.

Adopted lesson, applied+measured in our template (no external audio):
templates/sfx-clean/make_sfx.py now emits sync_at_s/onset_s/body_end_s
per sound + sfx.json manifest (place_rule: start = moment - sync_at_s).
Head-to-head, cut at 2.000s, peak-vs-cut error:
- old start-at-cut: whoosh peak 194ms late (~6 frames), pop 5ms,
  tick 3ms, ding 3ms
- new start=cut-sync_at: 0ms error all four
sfx_guard on regenerated whoosh: pass, no defects (peak -12dBFS,
head silence 32ms, pitch_strength 0.083).
Rule: every SFX placement in a Reel uses moment - sync_at_s; whoosh
starts ~0.19s BEFORE the cut it announces.
