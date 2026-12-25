# captions: rendered-edge geometry gate v2.3 (2026-12-25)

## Live search
- Web: short-form caption safe zones (aipoint.online, trendo.studio,
  captionsbro.app, hilyte.it, rotreel.com, all Dec 2026): right action
  rail ~10-15% of width (~140px at 1080), top strip ~10% (~190px),
  bottom 20-25%. No platform publishes a pixel spec; numbers are
  conservative starting points, consistent across sources.
- reel-captions-ass 0.1.0 MIT (PyPI 2026-12-07) already compared
  2026-12-25 02:14: generator duplicate, no guard — verdict stands,
  no new evidence. lattifai/cornball already documented. YouTube
  metadata 8 (SWwyT9W4tIE, WvQk7ngzLuM safe-zones, 7xxLt5FEq1E
  CapForge, 9k_nXBsH4gc, Aze0iosJCf0, Ykx0rpCT28U...): tutorials/
  GUI tools, no pipeline candidate above caption_guard+fairforth.

## Gaps measured on old guard (planted, test_geometry.py in goal
## hidden_files reels-tools-research/2026-12-25-2114-captions)
Old guard PASSed all three defects:
1. Right rail: MarginL/R 40/40, 20-char line fs84 est 974px fits its
   1000px margin box, but centred right edge x=1027 — under the
   like/comment/share rail. Box-fit was the only width check.
2. Tiny top caption: Alignment 8, Fontsize 36 — non-bottom styles
   were skipped wholesale (assumed brand/badge), so a top/middle
   caption style (our honey v2 is Alignment 7) escaped fontsize,
   safe-zone and width checks entirely.
3. Top UI: Alignment 8 MarginV 40 — caption under the header strip.

## Fix: caption_guard v2.3 (templates/captions-rtl)
- Caption style = dominant Dialogue style (most events), checked at
  ANY alignment; non-dominant top styles still skipped (Title/badge).
- Rendered edge geometry per line (alignment-aware left/centre/right):
  right edge > 940 (1080-140 rail) = defect; left edge < 40 = defect.
  Margin-box overflow alone demoted to warning: measured honey v2
  lines exceed their 720px box yet end at x<=874 (safe) — the box was
  a proxy for the rail before the edge could be computed.
- Top-aligned (7/8/9) MarginV < 190 = defect (top platform UI);
  bottom rules unchanged.

## Head-to-head
- Planted: right_rail/tiny_top/top_ui old PASS 3/3 blind -> new FAIL
  3/3 named; good GOLDEN (90/220/580) and good top v2 geometry
  (7, 60/300/1062, fs78) PASS both, no false fire.
- Real files: captions-golden 5->2 defects (3 box-overflow lines
  reclassified warnings, edges x<=892 safe; cue16 edge 955 stays
  defect + flash 0.27s), captions-v2 4->4 (9 box warnings, edges
  safe), honey-reference captions.ass 9->10 (new: cue1 edge 954
  under rail, on top of 9 flicker gaps).
Registry 304 validate OK, golden 9 pass. Factory lock unchanged.
Limits: 0.58em width estimate (font-dependent), rail/top numbers are
documented approximations, not platform specs.
