# Reels-critique-repair cycle 2026-12-26 18:26 — truncated audio stream cap

Question: what do I need for a million-view Reel? Capability 5 (measure/repair)
+ 3 (clean audible voice). Gap: critique passed a Reel whose audio stream
simply ends early.

- Before: honey-golden-v2 (85) with audio truncated at 20.0s of 25.8s scored
  85, caps [] — silencedetect finds no trailing segment when the stream ends,
  so the trailing-silence verdict never fires and the last scenes play mute.
- Fix: probe now reads per-stream durations; `stream_duration_verdict` in
  scripts/reels_critique.py caps at 40 when either stream ends >1.0s before
  the other (audio shorter = mute tail; audio longer = voice cut at loop),
  via score_caps (reaches maker_gate/simulate). Unknown durations and small
  container differences pass.
- After, same file: 85 -> 40, cap "audio stream shorter than video"
  (video 25.8s, audio 20.0s). Locked by CritiqueStreamDuration test.
- Limit: calibrated on one real Reel + planted truncation; 1.0s mirrors the
  trailing-silence threshold, a spec judgement not audience data. A left-only
  stereo plant was prepared but not scored this cycle (critique runtime).

Simulation: simulate.py workers=2, 16 trials in 78.3s, best proxy 40 capped
by repeated scene — ffmpeg line stays primary, no production claim.

Pending resolved before any addition: kdenlive UNDER_REVIEW -> EXPERIMENTAL,
unscored (official kdenlive.org: 26.12.0 released 2026-12-15; GPL-3.0
external tool only, no paid tier; no kdenlive/melt binary in this VM, so
Arabic RTL shaping and headless export vs ffmpeg are unmeasured; excellent
tool kept, not removed for non-use). Pending 32->31, cap 32->31.
audar-tts stays on the human-listening gate.

Live search github_stars reels-critique-repair: rea-video 22,004 /
PySceneDetect / VideoPipe / claude-real-video / claude-video-vision /
reelbench — all already registered/documented, no addition.
daily_top_tools: nothing exceptional (known=11, documented_no_add=4,
bad_keyword=2, unclear_license=1).
