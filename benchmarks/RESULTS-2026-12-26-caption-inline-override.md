# Captions axis 2026-12-26 10:14 — inline override bypass closed (caption_guard v2.7)

## Live search
- lattifai-captions resurfaced (Apache-2.0, 25+ formats, word-level ASS):
  already documented no-add 2026-12-25, no new evidence — not retested.
- Aegisub ASS tag spec + libass parse docs: override tags (\pos, \move,
  \an, \fs, \fscx/y, \alpha/\1a) replace style properties per event;
  \pos/\move anchor row follows alignment (1-3 bottom, 4-6 centre,
  7-9 top). No validator candidate checks these against a safe zone.

## Gap: style checks were bypassable per event
caption_guard verified the dominant *style* (94px, MarginV, BorderStyle,
font) but never inline overrides on dominant-style events. A perfect
style + {\pos(540,1750)} burns the caption under the platform UI;
{\fs30} shrinks it unreadable; {\alpha&HFF&} makes it invisible.
Measured on our own files: 5838 \pos across 80 ASS files, median
y=1560 alignment-5 centre fs96 -> bottom edge ~1608px, inside the
380px bottom UI zone — all passed the old guard.

## Fix: caption_guard v2.7 (templates/captions-rtl)
Dominant-style events only (title/badge overlays exempt):
- \pos/\move endpoints: bottom edge (anchor-row aware) > 1540px or
  top edge < 190px = defect.
- \fs scaled < 64px (en) / < 44 (ar) = defect; \fscx/\fscy < 70% defect.
- \alpha/\1a alpha >= C0 = defect (near-invisible).
Deduped per file so one bad generator = one named defect, not 70.

## Head-to-head (goal hidden_files reels-tools-research/2026-12-26-1014-captions/test_inline_override.py)
- Planted pos-bottom-UI / pos-middle-1560 / move-into-UI / fs30 /
  fscy50 / alpha-FF / 1a-F0: old guard 0 inline defects (blind 7/7)
  -> new FAIL 7/7, each named.
- Good no-override and good \pos(540,1340): 0 defects both.
- Non-dominant badge \pos(540,100): ignored, no false positive.
- Real golden captions-v3/v6/golden.ass: 0 new inline defects.
- Real stroop v6 captions.ass: inline bottom-edge 1606/1608px exposed
  (file already failed font/box/overlap defects; position debt now named).
Registry 308 validate OK, golden 9 pass. Engine note: emit captions
without \pos (style MarginV governs) or keep bottom edge <= 1540px.
