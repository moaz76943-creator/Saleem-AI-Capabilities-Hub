# Caption guard simulation — 2026-12-24 (cycle 11:26, captions-rtl)
Capability 2+4: hook caption present and scene-meaning chunks readable.
- 300 good Arabic karaoke SRTs (2-3 words, duration scaled to chars): 0 false positives.
- First generator used fixed 0.7-1.1s regardless of length and 278/300 tripped >21 chars/s — generator flaw (voice duration scales with text), fixed before judging the guard; threshold kept.
- 10 planted defect types x50: overlap, >3 words, flash, stale, gap, late first cue, Latin cue, stuck cue, bidi control, reading speed — 50/50 each.
- Limit: synthetic only; sync vs actual voice and beauty are human/cut_guard.
