# Viral-reels-makers cycle 2026-12-26 19:26 — dead audio channel cap

Question: what do I need for a million-view Reel? Capability 3 (clean
audible voice) + 5 (measure/repair). Gap: critique passed a Reel whose
voice plays in one ear only.

- Before: honey-golden-v2 (85, mono) re-muxed left-only stereo
  (L RMS -14.69 dBFS, R silent) scored 85 = clean, loudness -14.5 LUFS,
  caps [] — silencedetect, loudnorm and segment-loudness all hear the
  live channel, so a viewer on the dead earbud hears nothing.
- Fix: probe reads audio channels; `channel_stats` (one stereo decode,
  per-channel RMS + L/R correlation) and `channel_verdict` in
  scripts/reels_critique.py cap at 40 when a channel is silent or
  >20 dB below its voiced partner, and at 40 when correlation < -0.5
  (inverted phase: mono phone speaker cancels the voice; planted
  correlation measured -1.0, RMS [-14.72,-14.72]). Caps flow through
  score_caps to maker_gate/simulate. Mono and balanced stereo pass.
- After, same file: 85 -> 40, cap "dead audio channel",
  channel_rms_db [-14.69, null]. Locked by CritiqueDeadChannel test.
- Limit: calibrated on one real Reel + planted left-only/out-of-phase;
  20 dB / -0.5 are spec judgements, not audience data. A deliberate
  hard-panned stereo effect with voice centred still passes (voice
  keeps both channels voiced); voice panned hard to one side is
  exactly the defect capped.

Simulation: simulate.py workers=2, 16 trials in 99.3s, best proxy 40
capped by repeated scene on the synthetic proxy — ffmpeg line stays
primary, no production claim.

Pending resolved before any addition: shotcut UNDER_REVIEW ->
EXPERIMENTAL, unscored (live web audit, no code executed: 26.11.15
released 2026-11-15, GPL-3.0-or-later external tool only, no paid
tier/watermark/account on the official shotcut.org route — optional
paid Microsoft Store edition excluded — ~16k stars; no shotcut/melt
binary in this VM, so Arabic RTL shaping and vertical export vs
ffmpeg are unmeasured; excellent tool kept, not removed for non-use).
Pending 31->30, cap 31->30. audar-tts stays on the human-listening gate.

Live search github_stars viral-reels-makers: MoneyPrinterTurbo 150,924 /
hyperframes / OpenMontage / hypit (NOASSERTION, face-swap) / Pixelle-Video
(stale 2026-06) / video-shotcraft / Toonflow-app (documented no-add) /
brag / rea-video 22,015 / openmotion — all already
registered/documented, no addition.
daily_top_tools: nothing exceptional (known=11, documented_no_add=4,
bad_keyword=2, unclear_license=1).

Registry 309 (30 UNDER_REVIEW); generate+validate 0 errors;
unittest 66 OK; golden 9 pass/3 skip.
