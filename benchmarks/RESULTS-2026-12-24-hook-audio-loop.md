# Hook audio/loop extension — 2026-12-24 (axis: hook/retention)

Research: three-channel hook (visual + on-screen text + audio) inside
0–2.5s; most Reels views sound-on; seamless loop (last frame flows
into first) buys >100% APV; signaling the end early collapses
completion. Sources: cliplogic.pro retention-engineering guide
(2026-12-23), skillopedia short-form-video, Muvon/octomind-tap
video-hooks skill (GitHub), artsstory hook guide. Correlational
priors, not proof on our account.

Gap vs library: `templates/hook-2s/hook_check.py` was visual+text
only. No audio-onset gate, no loop-seam measure, no dead-tail gate
on the rendered file (beat_plan checks plan text; cut_guard checks
last-cut tail only).

Change (ours, MIT, stdlib+ffmpeg): audio onset via silencedetect
(defect >0.35s silent lead, or no audio stream), dead tail (static
last 1.5s aHash + >0.8s tail silence), loop-seam aHash distance
first<->last frame (metric always; defect >14 only `--expect-loop`).

Head-to-head, same 4 synthetic 10s videos (planted defects):
- good (onset 0.0, seam 0): old PASS, new PASS — no false positive
- bad_audio (1.4s silent lead): old PASS (missed), new FAIL onset 1.42s
- bad_tail (2s freeze+silence): old PASS (missed), new FAIL dead tail
  (tail_silence 2.29s, tail_motion 0) + seam 20
- bad_loop (ends far from start): old PASS (missed), new FAIL seam 20
Old 0/3 planted defects, new 3/3. Upgrade adopted in place; old
visual/text gates unchanged.

Limits: synthetic only; thresholds (0.35s / seam 14 / tail 0.8s) are
priors to recalibrate on real Reels + retention-exit data. Next:
run on every rendered Reel pre-scheduling alongside scene_pulse.
