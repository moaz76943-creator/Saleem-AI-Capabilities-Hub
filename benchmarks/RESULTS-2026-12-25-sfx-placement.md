# Clean SFX placement guard — 2026-12-25 22:44 cycle (sfx-clean)

Live search head-to-head vs registered stack (sfx-kit 78, foleykit 77,
Kenney 76, sfx_guard 80). New leads documented, not added:
- facebookincubator/Meta-open-sound: instruments CC0 but musical
  (banned); Oculus Audio Pack CC BY 4.0 (attribution owed per Reel),
  289 game/VR SFX incl. character vocals, musical stings, horror —
  red-line contamination, OGG, no sync metadata. Wider than Kenney
  but weaker on every gate that matters here. Documented no-add.
- ChrisWu132/game-sfx (909 CC0 MP3, MCP): 606/909 are Kenney (already
  ours), rest second-hand OpenGameArt/FSD50K, lossy MP3, no sha256/
  sync data vs selective sfx-kit/foleykit route. Documented no-add.

## Gap found in our own mix, then gated
sfx_guard checks a file before mixing; nothing verified the hit
landed in the final mp4. Dropped ffmpeg input, amix normalize, wrong
adelay, or volume 0.01 vs 0.10 all pass pre-mix gates while the
dossier claims foley. Built templates/sfx-clean/sfx_placement_guard.py:
FFT normalized cross-correlation of each planned hit in the decoded
final audio; defect corr < 0.45, |lag| > 70 ms, or est gain outside
0.3x-3x of plan.

Calibration (test_placement.py + test_late.py in cycle dir
2026-12-25-2244-sfx):
- Real honey-golden-v2: 4/4 cuts corr 0.997-1.000, lag +15 ms
  (AAC encoder delay), est gain 0.174 vs planned 0.10 (mono downmix
  path shift, hence the wide gain band). PASS.
- Planted on real voice: good pause placements PASS corr 1.0 lag 0;
  missing FAIL 4/4 (corr 0.13-0.21); late +150 ms FAIL lag 150;
  gain 0.01 FAIL est 0.0099; one-of-four dropped FAIL exactly that
  hit; late +50 ms PASS (inside tolerance).
- Buried-under-speech measurement: 62 ms click during speech corr
  0.11-0.17 at gain 0.10 (identical with/without the click), still
  <0.45 at gain 0.35, only 0.21-0.69 at 0.75 (peak -4.6 dBFS).
  Lesson locked in guard docstring: hits belong in pauses/at cuts
  (honey design already does this); never claim foley the final mix
  cannot show.
Registry unchanged (305); sfx-guard-check stays TESTED 80 with the
placement gate added to its template set.
