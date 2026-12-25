# caption_guard v2 — English word-highlight + safe zone (2026-12-25, axis captions)

## Defect found (real files, English-only production since 2026-12-24 23:02)
Old guard was Arabic-only: Latin share >40% = defect, and it treated each
per-word highlight Dialogue as a cue. On 6 real caption files it reported
40–255 defects, almost all false (Latin/flash/CPS/identical per word event),
so it could not gate English Reels at all — and real defects shipped:
MarginV 340 (domino-chain-en, rubber-band-en), 70 (slinky-drop-en),
150 (suction-cup-en) = caption inside platform UI; 21–22-char lines at
Fontsize 84–96 wider than the 1000px margin box (WrapStyle 2, no wrap).

## Change (templates/captions-rtl/caption_guard.py v2, stdlib, MIT ours)
- Language auto-detect from cue text (Latin majority = en; --lang en/ar forces).
- Word-highlight events (same chunk text, contiguous, colour tag moves)
  grouped into one on-screen chunk; flash/CPS/stuck/gap apply to the chunk.
  Identical raw repeated = stuck defect. Highlight event <0.05s = warning.
- Safe zone: bottom style MarginV scaled <380 defect (platform UI bottom
  ~380px, documented by shorts-caption-studio), 380–439 warning, >820 warning.
  Top brand/badge styles exempt. English Fontsize <64 defect / <76 warning.
- English line-width estimate 0.58em/char (measured DejaVu Sans Bold
  0.555–0.621 em/char at 84/96px via PIL) vs margin box = overflow defect.
- CPS: en >28 defect / >22 warning; ar unchanged 21/17. Overlap >0.03s
  defect, ≤0.03 rounding warning. Flash <0.30 defect / <0.40 warning.

## Head-to-head, same 6 real files (old defects -> v2 defects)
domino-chain-en 229->9 (MarginV340, 4 overlaps 0.04–0.16, 3 wide lines);
rubber-band-en 233->5 (MarginV340, 2 overlaps, 2 wide);
slinky-drop-en 255->4 (MarginV70, 2 wide, CPS32);
suction-cup-en 40->4 (MarginV150, 3 karaoke-stuck);
jar-lid-v10-en 254->3 (2 wide, last cue 1.16s early);
jar-lid-v5 (Arabic) 75->10, lang=ar correctly (MarginV290 + pre-existing
badge/gap defects). Planted 8/8: good English PASS (old: 9 false defects),
MarginV340/70, Fontsize50, wide line, stuck raw, overlap 0.2, Arabic-in-en
all FAIL with the named defect.

## External candidates (duplicate = head-to-head, not auto-reject)
- shorts-caption-studio (MIT, PyPI): ASS generator, word timing ESTIMATED
  from cue length — worse than our true word timestamps; adopted only its
  documented bottom-380px UI zone. Not adopted as generator.
- reel-captions-ass (MIT, pure Python): true word-timestamp ASS generator,
  5 styles — duplicates our assemble step, no guard/safe-zone checks.
  Not adopted; our generator + this guard is wider.
- ai-caption-maker (MIT, Remotion+faster-whisper large-v3): heavy render
  stack duplicating givemotion/ffmpeg burn-in. Rejected by weight.
- tscaps (AGPL-3.0 browser editor): GUI/hosted, not a pipeline gate. Rejected.

## Production rule from this cycle
English captions: MarginV 440–560 (480 default), Fontsize 80–88,
chunk ≤20 chars at 84px (≤3 words AND width check), run
`caption_guard.py captions.ass --duration 30` before burn-in; any defect
= fix chunking/style, never burn. Current domino/rubber files FAIL this
gate (MarginV340 + wide lines + overlaps) and must be fixed before judging.
Limits: width is an estimate (font-dependent); sync vs actual voice and
beauty stay human/«الصور» judgment.
