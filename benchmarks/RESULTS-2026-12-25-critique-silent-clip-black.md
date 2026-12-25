# Critique blind spots: silent / clipping / black hook — 2026-12-25 cycle (reels-critique-repair)

Capability served: (5) real measurement + repair at exit point, (2) hook
understood instantly. Gap: `scripts/reels_critique.py` — the pre-schedule
gate — could not see three defects that already hurt production (a Reel
once reached the owner with no sound; black first frame = black feed
thumbnail; peaks clipping on platform transcode while integrated loudness
looks fine).

## Planted-defect A/B (same 6s 540x960 proxies, before -> after)
- noaudio.mp4 (red, no audio stream): BEFORE loudness=None, no audio
  defect, score 20. AFTER `has_audio=false` + "no audio stream (silent
  Reel)" defect, score 5.
- clipped.mp4 (blue + 440Hz at +20dB): BEFORE only "loudness -1.75".
  AFTER `true_peak_dbtp=+2.3` + "true peak > -1.0 (clipping risk)".
- blackhook.mp4 (1s black -> green): BEFORE hook_motion passed
  (black->scene is a huge aHash distance), no black defect, score 35.
  AFTER `first_frame_mean=0.0` + "black/near-black first frame", score 20.
- Controls: saturated blue first frame mean 15.6 does NOT false-fire
  (threshold 12; pure black ~0); healthy orange+audio proxy gains no new
  defect. 3/3 planted caught, 0 false fires.
- Locked by `CritiqueSilentClipBlackHook` in tests/test_skills.py.

## Pending resolution attempt (sfx-clean, resolve-before-add)
Oldest resolvable pending in rotation: earshot (UNDER_REVIEW since
2026-12-23). Live github_stars sfx-clean: earshot 7,785 MIT pushed
2026-12-19 (registered), new lead romainsimon/uisfx 1,002 MIT pushed
2026-09-08. Text-only audit (cloned code NOT executed — execution-risk
refusal, same as sfx-kit 2026-12-24):
- earshot @613c867: MIT, base deps numpy/scipy/soundfile/soxr/numba,
  922 designs, BUT catalogue includes "three short music loops" + drums —
  category whitelist mandatory under the no-music rule; provenance of 309
  learned designs still unaudited. Stays UNDER_REVIEW, unscored.
- uisfx @9950fe6: MIT code + CC0 audio/art (LICENSE-AUDIO read), zero
  runtime deps, 936 procedural sounds, 78 cues x 12 packs; packs like
  dreamy/zen (chimes/blooms) are music-adjacent — cue whitelist needed.
  NOT added: pending cap 59/59 full and no test = no entry score; waitlist
  here. Next sfx cycle: selective CC0 audio-file test like sfx-kit
  (download files only, sha256, sfx_guard) once a slot frees.
- daily_top_tools refreshed 2026-12-25: unsloth/Graphite/FunASR/openmotion,
  all known/filtered, none exceptional-new for the five capabilities.
