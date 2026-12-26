# Captions axis 2026-12-26 14:44 — event/style invisibility bypasses closed (caption_guard v2.8)

## Live search
- Subtitle Studio (HF, updated ~2026-12-19): proprietary free Windows
  binary, Whisper-large karaoke generator — rejected documented no-add
  (closed binary = security gate; ASR-timestamp generator solves a
  non-problem, our captions come from known script + aligner).
- ideaconnect/reels-magician (BSD-3, created 2026-11-01): whole
  Windows/Linux app (Whisper + local Qwen + subject crop + captions);
  caption part duplicates tested faster-whisper + caption_guard,
  unstable preview — documented no-add, no head-to-head value.
- Subtitle Edit 5.4 word-by-word/karaoke effects: GUI editor, not an
  automatable gate — documented no-add.

## Gap: fields the guard never parsed
v2.7 closed inline override tags, but three ASS layers still bypassed
every check while the style stayed a perfect 94px/MarginV580:
1. Per-event Dialogue MarginL/R/V fields override the style when
   non-zero — never parsed. Our own prototypes carry MarginV=175
   events (under platform UI).
2. Style PrimaryColour/SecondaryColour alpha + ScaleX/ScaleY never
   read: 3 of our own styles carry PrimaryColour alpha 99 (60%
   transparent); SecondaryColour == PrimaryColour makes the karaoke
   highlight move invisibly.
3. Inline \fad longer than half the cue (never fully opaque) and
   \clip shorter than the font (glyphs cut) unchecked.

## Fix: caption_guard v2.8 (templates/captions-rtl)
- Event MarginV nonzero: bottom align scaled <380 / top <190 defect;
  event MarginR nonzero scaled <140 defect (right action rail).
- Style PrimaryColour alpha >=C0 defect, >=80 warning; dominant style
  + real \k tags: SecondaryColour alpha >=C0 or RGB == primary defect.
- Style ScaleX/ScaleY <70% defect.
- Inline \fad fade-in >600ms and >half the cue defect; \clip height
  <0.8*font or width <200px defect. Dominant style only, deduped.

## Head-to-head (goal hidden_files reels-tools-research/2026-12-26-1444-captions/test_v28.py)
- Planted event-marginv175 / event-marginr40 / primary-alphaFF /
  secondary-eq-primary / secondary-alphaFF / scalex50 / fad900 /
  clip-short: old guard blind 8/8 -> new FAIL 8/8, each named;
  primary-alpha99 -> warning (washed out).
- Good and good-\fad(180,180): 0 defects both guards.
- Real corpus: 68 captions*.ass files, 0 v2.8 findings (no false
  positives); golden captions-v3/v6/golden.ass 0 new defects.
Registry 309 unchanged, validate OK, 59 tests OK. Engine note: emit
event margins 0 (style governs), opaque PrimaryColour, SecondaryColour
distinct from primary whenever \k karaoke is used.
