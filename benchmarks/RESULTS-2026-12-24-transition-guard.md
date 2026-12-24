# Transition guard + whisper-cpp resolution — 2026-12-24 20:26 cycle (transitions)

Capability served: 4 (scene meaning changes ~every 2.5s, never darkness).
Gap: cut_guard checks the plan, av_drift_guard clip sync, video_guard
head/tail; nothing saw final pixels, so dip-to-black / black-frame
render gaps mid-Reel passed every gate.

## transition_guard.py (ours, stdlib+ffmpeg, MIT)
Mean luma 10fps; defect = near-black (mean<14) run >=0.3s away from
head/tail; short bright->black->bright classified dip-to-black.
- Simulation: 300 clean series (scenes incl. dark-readable 22-180) 0 FP;
  planted dip 100/100, black gap 100/100, dark readable scene 100/100 pass.
- Real ffmpeg: gradients clip PASS (min luma 134.7); white-black(0.6s)-white
  FAIL "dip-to-black transition 2.0-2.6s" exit 1.
Limit: global luma only; thresholds are production rules, not viewer data.
Next: run on a real Reel before scheduling.

## whisper-cpp resolved TESTED_NARROW 58 (pending 64->63)
Isolated venv pywhispercpp 1.5.1 (deleted after), ggml-tiny 74.1MB
(MIT weights), CPU: load 2.0s; 2s 440Hz tone took 67s on this shared
1.5-CPU box and hallucinated "[مجال]" on non-speech. Slower and less
safe here than faster-whisper (TESTED 72); keep documented, do not use
as pronunciation gate without VAD + a real Arabic speech A/B.
