# Caption guard simulation — 2026-12-24 (cycle 11:26, captions-rtl)
Capability 2+4: hook caption present and scene-meaning chunks readable.
- 300 good Arabic karaoke SRTs (2-3 words, duration scaled to chars): 0 false positives.
- First generator used fixed 0.7-1.1s regardless of length and 278/300 tripped >21 chars/s — generator flaw (voice duration scales with text), fixed before judging the guard; threshold kept.
- 10 planted defect types x50: overlap, >3 words, flash, stale, gap, late first cue, Latin cue, stuck cue, bidi control, reading speed — 50/50 each.
- Limit: synthetic only; sync vs actual voice and beauty are human/cut_guard.

## ASS karaoke extension (2026-12-24, reels-tools-research axis: captions/tashkeel)
Gap: guard parsed SRT only; burned format is ASS with `\k` tags — unchecked.
Live candidates head-to-head on one Arabic ASS sample (4 cues, planted:
cue2 `\k` sum 0.2s vs 1.0s cue, cue3 `\k` sum 4.0s vs 1.5s cue + overlap,
cue4 7 words):
- caption-forge-mcp (github.com/anshumanofficial2002-cpu/caption-forge-mcp,
  MIT, commit d344f5c, no network/exec in src, deps MCP SDK+zod): caught
  overlap + CPS/line, missed BOTH `\k`-sum defects (no `\k` handling in
  src), false-flagged vocalized cue1 line/CPS (tashkeel counted as chars).
  Wider (convert/reflow/reels-chunk) but weaker on our Arabic karaoke gate;
  0-track-record single-commit repo. REJECTED as replacement; not added
  (WIP cap 67/67 full) — queue only if reflow-from-word-timestamps needed.
- subtitle-mcp (0xmortuex, MIT, 0 stars): ASS convert drops styling, no
  karaoke check. REJECTED by comparison. Apify subtitle-qc (hosted/remote)
  and Agensi caption-check (account) fail free/local gate. YouTube search
  returned empty.
Applied instead: caption_guard.py now parses ASS (Format order honoured),
checks `\k/\kf/\ko/\K` sum vs cue duration (>0.25s early = stuck highlight,
>0.25s overrun = last words never highlight), PlayRes 1080x1920 warning,
no-karaoke warning; CPS/line length now base-letters only (tashkeel
combining marks excluded) for SRT+ASS.
Simulation: 60 good ASS sets 0 false positives (first generator made
genuinely >21cps cues, 31/60 flagged — generator fixed to ≤15cps, guard
threshold unchanged); 8 planted ASS defect types all caught; SRT vocalized
regression pass. Limit: synthetic; per-word sync vs voice + beauty human.
