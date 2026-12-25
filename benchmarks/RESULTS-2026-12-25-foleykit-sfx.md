# Clean SFX foleykit head-to-head — 2026-12-25 12:44 cycle (sfx-clean)

Live search: foleykit (rudqlsdla, MIT code / CC0 rendered sounds) grew
335 -> 1000 sounds since documented no-add; ears (game-senses, MIT,
band-masking vs music bed) + audio-mcp (MIT) documented no-add —
sfx_guard already gates masking vs voice RMS, band-masking noted as
future lesson only, no new dependency.

## foleykit selective test (catalog v0.3.0, 1000 CC0-1.0 records)
7 short phenomenon/transition files (dash, bubble_swipe, bounce,
card_flip, puddle_splash, bubble_back, land), site mp3 decoded, no
code executed, same sfx_guard as sfx-kit test:
- Raw: 1/7 pass vs sfx-kit 6/7. Peaks -1.43..-3.12 dBFS (LUFS -16
  normalization) compete with voice; 3 tail-silence, 1 duration 1.4s.
- Peak metadata accurate: catalog `peak` vs measured peak error
  1-5 ms on 7/7 — no sfx-kit sync-semantics split trap; explicit
  onset/peak/end per sound, placement = cut - peak.
- Repair (trim to end+0.05 cap 0.75s + peak-normalize -12 + fade):
  7/7 guard pass. pitch_strength bounce/land/bubble 0.73-0.88
  tonal-ish, human ear final judge.
- Wider than sfx-kit where useful: props material drops/bounces (93),
  nature one-shots, seeded re-roll render CLI (untested, code not run).
- Weaker: site audio lossy mp3 (WAV only via render/export code),
  hot raw levels, long tails, young 5-star repo, no sha256 manifest.

Verdict: foleykit TESTED_NARROW 77 — below sfx-kit 78 (raw pass +
lossless + sha256), above Kenney 76 (width + peak metadata).
Complementary selective source for props/nature phenomenon sounds;
sfx-kit stays preferred, make_sfx seeded takes primary.
Rules: selective only (props/nature/trailer one-shots; never
ui success/notification, game magic, mecha alarms, animal calls),
mandatory trim+peak-normalize -12 + sfx_guard per file, place at
cut-peak, human ear on tonal-ish files.
