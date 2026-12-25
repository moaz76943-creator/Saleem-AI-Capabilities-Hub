# Critique silent-track + late-voice caps — 2026-12-26 (00:26 reels-critique-repair cycle)

Capability served: (5) measure/repair + (2) hook understood in first 2s.
Question: what do I need for a million-view Reel? A gate that cannot pass
a Reel with no audible voice.

## Gap (measured before, same real sample)
Base: honey-golden-v2.mp4 (25.81s, critique 85, LUFS -14.48, 9 silences/2.59s).
- Silent audio track planted (anullsrc muxed, stream present): scored **85**.
  One 25.79s silence = one generic defect; loudness None = no defect.
  The no-audio-stream cap never fired because a stream existed.
- Voice delayed 2s planted (adelay, leading silence 2.09s): scored **85**.
  Leading silence was never distinguished from mid-sentence pauses;
  half the 0-2s hook window was silent with no specific defect.

## Fix
`silence_verdict()` in scripts/reels_critique.py (pure, unit-tested):
- has_audio and (loudness unmeasurable or silence ratio >= 0.90):
  defect + hard cap 20 (same viewer defect as no audio stream).
- else leading silence > 1.0s: defect + hard cap 40.
Caps flow through score_caps to maker_gate (REJECT) and simulate
rank_score, like the existing hard caps. New fields in critique output:
leading_silence_s, silence_ratio.

## After (same three files)
- original: 85, leading 0.0s, ratio 0.10, no caps (unchanged).
- silent track: 85 -> **20**, cap "silent/near-silent audio track".
- voice delayed 2s: 85 -> **40**, cap "voice starts after 1s".

Locked by tests/test_skills.py::CritiqueSilentTrackLateVoice
(silent cap, late cap, clean pass, no-audio not double-capped).

## Limits
- Thresholds calibrated on one real Reel + planted variants; a Reel
  whose first word legitimately lands at 1.1s is flagged (repair text
  says trim; judge decides). Near-silent-but-audible tracks below the
  -45dB silence floor with measurable loudness rely on the LUFS defect.
- Critique runtime ~75s/file on shared CPU (full stepped-animation
  decode); not addressed this cycle.

## Pending resolved before any addition
losslesscut -> EXPERIMENTAL unscored (connector audit HEAD 89a3d70,
active 2026-12-16; GPL-2.0-only external only, Electron GUI,
keyframe-snapped cuts; ffmpeg stream-copy stays primary; no code
executed). UNDER_REVIEW 48 -> 47, cap 48 -> 47. audar-tts stays gated
on human listening; rea-video (domain pending) unchanged, no new
evidence answering its recorded blocker.

## Discovery
github_stars reels-critique-repair: rea-video/PySceneDetect/VideoPipe/
claude-real-video/claude-video-vision/reelbench — all registered or
documented no-add. daily_top_tools: nothing exceptional
(known=11, documented_no_add=4). No addition.
