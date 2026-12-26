# captions: script-word match gate v2.4 + legends-captions rejected (2026-12-26)

## Live search
- legends-captions (avalonreset, MIT, 6 stars, 9 releases, zero-dep
  Python, 1.6MB clone): active-word ASS from word timings + ASR-repair
  policy + audit manifest. TESTED head-to-head on real honey fairforth
  word timings (71 words, 1080x1920, fs94): word mode = 71 single-word
  events, Alignment 5 margins 0, no chunking, no karaoke highlight —
  caption_guard 35 defects (flash/CPS/flicker); line mode = 1 event
  with the whole 71-word script. REJECTED as generator vs our chunked
  karaoke ASS (GOLDEN MarginL90/R220/V580, <=15 chars). Its ASR-repair
  policy solves a problem we do not have (known script + fairforth
  align, not ASR text); proportional redistribution already killed
  2026-12-25 (MAE 246ms). Documented no-add, clone deleted.
- Song-MMS-Aligner (2026-12-14): weights CC BY-NC-SA — rejected at
  license gate, vendor MAE 106ms also worse than fairforth 47ms.
- srt-check (PyPI, zero-dep SRT/VTT validator): repeated-text/word-loop
  checks are ASR-output defects; our captions come from a known script.
  Documented no-add — but it exposed the real gap below.

## Gap: burned words were never checked against the script
Captions are generated from a known script, yet caption_guard verified
only timing/geometry/style. A dropped, duplicated or reordered word in
the ASS passed every check silently.

## Fix: caption_guard v2.4 `--script <file>` (templates/captions-rtl)
- Grouped chunk word sequence (dominant style only; title/badge
  overlays excluded) must equal script word sequence exactly after
  case/punctuation/diacritic normalization; difflib opcodes name the
  first mismatches with word position and counts. Opt-in, fail-closed
  when supplied.

## Head-to-head (test_script_match.py, goal hidden_files
## reels-tools-research/2026-12-26-0114-captions)
- Planted dropped/duplicated/swapped word: old guard 0 script defects
  (blind) -> new FAIL each, exact word named. Good + case/punct-only
  variants: 0 script defects both.
- Real files vs honey script (71 words): captions-golden/v2/v3/v6 and
  legends.ass all 0 script defects. First version false-fired on v2
  Title overlay ("WATER SPLASHES. HONEY FOLDS.", +4 words) — fixed by
  dominant-style exclusion, re-verified 0.
Registry unchanged. Factory lock unchanged; engine should pass
--script with the job script so the gate is always on in production.
