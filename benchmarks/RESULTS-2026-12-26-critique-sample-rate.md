# Critique cycle 2026-12-26 22:26 — telephone sample-rate cap

Question: what do I need for a million-view Reel? Capability 5 (measure/repair)
+ 3 (voice intelligible). Gap documented open last cycle: critique passed
8kHz telephone audio.

- Planted A/B on honey-golden-v2 (clean 85, 96kHz): resampled to 8kHz scored
  85 = clean before the fix — probe never read sample_rate and every audio
  check hears the muffled voice fine, but consonants above 4kHz are gone.
- Fix: probe reads sample_rate; `sample_rate_verdict` in
  scripts/reels_critique.py — <22050Hz defect + hard cap 40 via score_caps
  (reaches maker_gate/simulate). Kokoro-native 24kHz passes; unknown and
  no-audio pass (no-audio has its own cap).
- After, same file: 85 -> 40, cap "low audio sample rate", rate 8000.
  Locked by CritiqueSampleRate test (8k/16k capped, 24k/48k pass).
- Limit: calibrated on one real Reel + planted resample; 22050 floor is a
  spec judgement, not audience data. CRF45 low-bitrate video remains a
  documented open gap for a later cycle.

Simulation: simulate.py workers=2, 16 trials in 106.2s, best proxy 40 capped
by repeated scene — ffmpeg line stays primary, no production claim.

Pending resolved before any addition: z-image-turbo UNDER_REVIEW ->
EXPERIMENTAL, unscored (live web audit, no weights downloaded: Tongyi-MAI
6B S3-DiT 8-step, Apache-2.0 code+weights commercial, BF16 16GB VRAM class /
FP8 ~8GB / GGUF Q4 ~6GB + quantized Qwen3-4B encoder, no GPU here so quality
vs Flow/Nano Banana unmeasured and Flow stays primary; excellent model kept,
not removed for non-use). Pending 28->27, WIP cap 28->27. audar-tts remains
on the human-listening gate.

Live search github_stars reels-critique-repair: rea-video 22,043 /
PySceneDetect / VideoPipe / claude-real-video / claude-video-vision /
reelbench — all already registered/documented, no addition. daily_top_tools:
nothing exceptional (known=11, documented_no_add=4, bad_keyword=2).
