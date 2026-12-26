# Simulation cycle 2026-12-26 21:26 — A/V sync offset cap

Question: what do I need for a million-view Reel? Capability 5 (measure/repair)
+ 3 (voice intelligible and in sync with caption/scene). Gap: critique passed
a Reel whose voice runs behind every caption/scene change.

- Planted A/B on honey-golden-v2 (clean 85): three variants all scored 85 =
  clean before the fix — audio start_time +0.589s (A/V offset), 8kHz audio,
  CRF45 video (255kbps). This cycle fixes the sync hole; 8kHz/CRF45 remain
  documented open gaps for later cycles, not silently claimed covered.
- Fix: probe reads stream start_time; `av_sync_verdict` in
  scripts/reels_critique.py — |audio_start - video_start| > 0.25s is a defect
  + hard cap 40 via score_caps (reaches maker_gate/simulate). AAC priming
  (~0.023s), equal shift of both streams and unknown starts pass.
- After, same file: 85 -> 40, cap "audio/video out of sync", av_offset_s
  0.589; clean original stays 85 (offset 0.0). Locked by CritiqueAvSync test.
- Limit: calibrated on one real Reel + planted offset; 0.25s is a spec
  judgement (caption/word sync), not audience data. Start-time only: drift
  inside the file (clock skew) is not measured.

Simulation: simulate.py workers=2, 16 trials in 93.0s, best proxy 40 capped
by repeated scene — ffmpeg line stays primary, no production claim.

Pending resolved before any addition: qwen-image UNDER_REVIEW -> EXPERIMENTAL,
unscored (QwenLM/Qwen-Image 8,564 stars, Apache-2.0 code+20B weights, HEAD
6b5e1f5 2026-02-10, FP8 ~24GB VRAM, no GPU here; Flow/Nano Banana stays
primary; excellent model kept, not removed for non-use; successor 2.1
research-license excluded). Pending 29->28, WIP cap 29->28. audar-tts remains
on the human-listening gate.

Live search github_stars simulation: rea-video 22,040 / PySceneDetect /
VideoPipe / claude-real-video / claude-video-vision / reelbench — all already
registered/documented, no addition. daily_top_tools: nothing exceptional
(known=11, documented_no_add=4, bad_keyword=2).
