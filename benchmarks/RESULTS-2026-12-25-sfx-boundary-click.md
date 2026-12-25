# Clean SFX boundary-click gate — 2026-12-25 17:14 cycle (sfx-clean)

Live search head-to-head vs registered stack (sfx-kit 78, foleykit 77,
Kenney 76, sfx_guard 80, earshot UNDER_REVIEW). New leads documented,
not added (cap 52/52, resolve-before-add):
- bianbianzhu/procedural-sfx (MIT, numpy/scipy synth + event mixer with
  voice ducking/masking report + linear-gain mastering): synth recipes
  conflict with the locked GOLDEN rule (NumPy/synthetic SFX banned,
  Foley CC0 only); masking/mastering already covered by sfx_guard
  --voice/--at + -14 LUFS gate. Documented no-add.
- GhazaGG/Game-Sound-Effect-for-Claude (MIT skill, click-proof synth,
  CC0 Freesound pipeline needs key, "doctor" metrics: true peak, LUFS,
  crest, brightness, harsh/aliasing): synth + key pipeline conflict;
  its click-proof envelope lesson (always end at zero) applied below.
- Robj1925/free-sfx-library (7,863-file aggregate of 13 sets, ~2GB,
  includes music beds): second-hand provenance vs our selective
  sha256-checked sfx-kit/foleykit route; wider but weaker evidence,
  music-bed contamination risk. Documented no-add, not a replacement.

## Applied independently: sfx_guard boundary-click gate
Gap: sfx_guard measured DC/clipping/peak/masking/anti-phase but not the
first/last sample. A foley file trimmed mid-waveform (cap-trim repair
path without its fade, or a tight selective cut) steps from silence to
near-peak in one sample when spliced into the mix = audible click no
gate caught.
Calibration on 61 real files (Kenney 51 raw + foleykit-fixed 7 +
uisfx-fixed 3): worst endpoint -24.3 dB rel peak (rollover3 start),
worst end -28.3 dB rel (click2). Gate: endpoint within 18 dB of peak
AND above -36 dBFS = defect (3-5ms fade or zero-crossing re-trim).
Head-to-head (test_boundary_click.py in cycle dir):
- Real files: 61, boundary false positives 0.
- Planted mid-waveform trims of real fixed files, old guard PASS blind
  4/4 -> new FAIL 4/4 (snap start rel -0.0 dB, drag end -3.5, dash
  start -8.6, bubble_swipe end -7.6).
- Same planted file repaired with 5ms fades: PASS; good original PASS.
Metrics endpoint_start_rel_db / endpoint_end_rel_db now in guard JSON.
Registry unchanged (303), sfx-guard-check stays TESTED 80 with the new
gate in its test evidence.
