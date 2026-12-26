# Critique trailing-silence cap — 2026-12-26 (reels-critique-repair cycle)

Capability served: (5) real retention measurement/repair + (4) meaning
change to the loop point. Question: what do I need for a million-view
Reel? A gate that cannot pass a Reel whose voice dies before the end.

## Gap (measured, same sample)
- Clean sample: honey-golden-v2.mp4 (25.81s) critique score_proxy 85,
  leading 0.0s, no trailing silence segment.
- Planted: same file, audio muted from 22.8s (video copy, scenes keep
  moving in silence, last ~3.0s dead air). Before fix: score_proxy 85
  = clean original. Gated integrated loudness ignores the tail
  (-14.54 LUFS) and the extra silence only raised a count inside the
  existing generic "silences >0.22s" defect. silence_verdict checked
  leading silence and total ratio, never the tail.

## Fix
`silence_verdict` in scripts/reels_critique.py now reports
`trailing_silence_s` (last silence segment ending at duration) and,
above 1.0s (safe loop tail is ~0.3-0.5s), adds defect
"voice ends early: Xs trailing silence at the loop point" + hard cap
40, mirroring late-voice. Silent-track cap 20 still owns the whole-
track case (no double count); late voice + dead tail both fire.

## After (same samples)
- Planted muted-tail: 85 -> 40, trailing_silence_s 2.92, cap
  "trailing silence over 1s".
- Clean original: 85 unchanged, trailing 0.0, no caps.
- Locked by test CritiqueSilentTrackLateVoice (tail cap, safe 0.4s
  tail passes, late+tail both fire).
Limit: calibrated on one real Reel + planted variant; threshold 1.0s
is a loop-tail judgement, not audience data.
