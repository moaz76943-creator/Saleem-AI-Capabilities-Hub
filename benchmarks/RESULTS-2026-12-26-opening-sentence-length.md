# RESULTS 2026-12-26 opening sentence-length gate (hook/retention axis)

Live search: Shine-audience-lab (github.com/shine9527-hash/Shine-audience-lab,
MIT, 12 stars, created 2026-12-20, zero-dep Python+ffmpeg) is new and not
in the registry. Head-to-head vs our stack: its local free path is a
0-2s/2-5s pacing split + 4-light script scan + review prompts; its scoring
core (Opening PK, Jev X-Ray, dual-lens) needs Gemini/Doubao API calls
(paid/quota, per-request confirmation) and its 24-25h calibration overlaps
signal_calibration.py + retention_exit.py, which are wider (fail-closed
n>=12, age>=14d, BH correction). Verdict: documented no-add (WIP cap
46/46 full anyway); not a replacement for hook_check/youtube-agent-skill/
retention-exit-analyzer. reels-analyzer, hook-analyzer, shortform-analyzer
verdicts stand (calibration adopted / rejected / paid key).

Gap its pacing split exposed in ours: opening_script_defects measured
words_by_3s only. A 16-word line 2 (~6s at 160 WPM) passed every gate --
hook lands, then one long line drags with no new information beat inside
the 0-5s swipe window. tts_script_guard only catches >25-word sentences.

Applied independently in templates/hook-2s/hook_check.py:
- Defect: sentence starting <5s running >3.5s (estimated at wpm, or real
  duration when (text, start, end) voice timings are passed).
- Metrics only: words_0_2_est, words_2_5_est (pace is factory-locked,
  same reason words_by_3s never gates).

Head-to-head (same scripts, before vs after):
- Planted long line2 (16w, 6.0s) and long line3 (17w, 6.4s, start 3.8s):
  old 0 defects 2/2 blind -> new FAIL 2/2 named with start/duration.
- Real GOLDEN honey script, estimated and real voice-times-v2 timings
  (line2 2.84s, line3 3.03s): 0 defects both; words_0_2 5.3 est / 7.0
  real, words_2_5 8.0 both.
- Housekeeping regression still FAILs; good short opening PASSes;
  long sentence starting after 5s stays legal.
Registry 305 unchanged, validate OK, 53 tests OK. Factory lock unchanged.
Limits: threshold calibrated on one real script family (honey) + planted
cases; re-check against the first non-honey GOLDEN script timings.
