# Splice click guard — 2026-12-24 22:44 cycle (axis: editing/transitions)

## External candidates (live search, rejected/narrowed with reason)
- Cutline (MIT, 29 stars, updated 2026-12-24) / CapRust (MIT, 10 stars,
  Windows .exe) / OpenVideo (MIT, 13 stars, Remotion/Cloudflare): GUI
  CapCut-style editors. Narrower than ffmpeg TESTED 90 (58 xfade
  transitions verified in local ffmpeg 9.1) + vawe TESTED_NARROW for
  agent rendering; Windows/Electron/runtime-download risk, no Arabic
  RTL evidence. REJECTED for our agent pipeline, no install.
- MovieLite (MIT): transitions = crossfade/dissolve/blur only vs
  ffmpeg xfade 58 + gl-transitions TESTED 76. Narrower duplicate,
  REJECTED by scope numbers.
- vibe-editing audit-audio skill: right defect list (splice pops,
  DC jump) but third-party skill install = untrusted code; its
  transferable idea (waveform-discontinuity gate) implemented ours.
- Click/splice finder (browser tool, no repo/license found): method
  lead only (prediction-error, fade-length measurement). Not adopted.

## Gap
cut_guard=plan, av_drift=sync, transition_guard=pixels,
deliver_guard=container. Nothing heard the final audio: a hard cut
mid-waveform or slope reversal at zero crossing clicks audibly and
passed every gate.

## splice_guard.py (ours, MIT, stdlib+ffmpeg) templates/editing/
Mono 48kHz decode. Defect: sample jump >=0.08 at >=6x local diff RMS
(+-20ms excl +-1ms), or bend (2nd diff) >=0.02 at >=10x local bend
RMS. Level step >=10dB/100ms = warning only (may be emphasis).

## Head-to-head, same 11 synthetic 3s cases (planted)
Defects caught 5/5: hard splice (jump 1.0), DC jump 0.21, abrupt
silence->peak 0.5, single-sample click 0.96, zero-cross bend 0.029
(bend_ratio 96; absolute-threshold v1 missed it, ratio fixed it).
Clean pass 6/6: tone, 8ms-crossfade splice, faded start, pop SFX
(max jump 0.054), speech-like AM harmonics+noise (max jump 0.117
but local movement high -> ratio low), level jump (warning 12dB).

## Repair head-to-head: blanket ffmpeg adeclick (default) vs targeted crossfade
adeclick: hard splice STILL FAIL (jump 1.0->0.5), zero-cross bend
STILL FAIL (0.029->0.028), single click fixed; but changed 8.85% of
speech-like samples (max diff 0.19) and rewrote first 41ms of clean
tone. Targeted 8ms crossfade at the cut: PASS, touches 8ms only.
Verdict: guard + targeted crossfade primary; adeclick only for
isolated single-sample clicks, never blanket on voice.

Limits: synthetic thresholds; real Arabic voice + SFX mix may shift
ratios — recalibrate on rendered Reels, keep pop/plosive cases.
Next axis: clean SFX.
