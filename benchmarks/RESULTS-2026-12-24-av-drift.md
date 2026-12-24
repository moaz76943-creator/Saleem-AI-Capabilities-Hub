# A/V drift guard — 2026-12-24 (editing/transitions axis, 17:14)

Live search: YouTube metadata (CapCut/Premiere tutorials only, nothing
adoptable) + GitHub. Candidates head-to-head vs registered tools:
- Pranav-Conova/video-reverse-engineer (editast): MIT, 19 stars, pushed
  2026-12-21, 45MB repo, RapidOCR/scipy deps — REJECTED as replacement:
  PySceneDetect already TESTED for cuts; editast adds beat/BPM (music,
  banned for us) and OCR we cover elsewhere. No measured superiority.
- SiddharthFulia/scene-cut-detector: MIT, 0 stars, pushed 2026-06-01 —
  REJECTED: unproven vs TESTED PySceneDetect.
- kajisho5/ffmpeg-skill: already registered/quarantined, no re-test.
- Adopted lesson (newvillanueva/ark-director ffmpeg-scene-transitions
  SKILL.md): clip audio often ~90ms/30s shorter than video (AAC padding);
  xfade walks video time, acrossfade walks audio time, so sync drifts
  per boundary. cut_guard trusted plan timings and could not see this.

Tool: templates/transitions/av_drift_guard.py (stdlib+ffprobe, MIT ours).
Probes each clip pre-assembly, fails closed |audio-video|>0.04s or
cumulative >0.04s, prints exact apad=whole_dur=<video> remedy.

Head-to-head, same 3 synthetic clips (4.000s video / 3.910s audio each,
xfade+acrossfade 0.5s):
- naive assembly: final video 11.000s, audio 10.730s, drift -0.270s FAIL
- apad=whole_dur per clip + settb=AVTB: video 11.000s, audio 11.000s,
  drift 0.000s PASS
- guard on the 3 raw clips: FAIL exit 1, cumulative -0.27s, remedy each.

Rule: run av_drift_guard on scene clips before any xfade assembly and on
the final file before scheduling (with cut_guard + hook_check).
Limit: duration equality is necessary, not sufficient — intra-clip sync
still needs listening/peer judgment.
