# Critique format verdict — 2026-12-26 (cycle 12:26, reels-critique-repair)

Capability served: (5) real measurement/repair + (2) hook seen instantly
(a blurry/choppy export wastes the hook second).

Gap measured on honey-golden-v2 (1080x1920/30, score 85):
- downscaled 360x640 export scored 85 = clean original
- re-timed 12fps export scored 85 = clean original
probe() read width/height/fps but only verticality was judged.

Fix: format_verdict() in scripts/reels_critique.py — below 720x1280
or below 24fps is a defect with hard cap 40 (spec 1080x1920/30),
wired into defects + score_caps (maker_gate/simulate see the cap).
After, same files: 360x640 -> 40 (low resolution), 12fps -> 40
(low frame rate); spec and 720x1280/24 floor pass. Locked by
tests CritiqueFormatVerdict.

Limit: calibrated on one real Reel + planted exports; thresholds are
delivery-spec floors, not audience data. Aspect-ratio deviation
(e.g. 3:4 vertical) still unjudged — next candidate gap.

Pending resolved before adding: languagetool -> EXPERIMENTAL, no
score. Connector audit 2026-12-26: 15,408 stars, HEAD 78f091f same
day, Java core LGPL-2.1-or-later, premium/cloud paid excluded; no
Java here so accuracy/RAM unmeasured. Kept (excellent, not removed
for non-use); retest with isolated JDK on planted German errors.
UNDER_REVIEW 40 -> 39.

Live search github_stars reels-critique-repair: top results already
registered/documented no-add (rea-video 21,943 / PySceneDetect /
VideoPipe / claude-real-video / claude-video-vision / reelbench).
daily_top_tools: nothing exceptional (known=11, documented_no_add=4).

Simulation: 1 round workers=2, 16 trials, 71.3s; best variant
(motion+scene change, hook 0, silence 0) proxy score 40 — capped by
repeated-shot on the synthetic proxy, as in the 10:26 round; not a
production claim. Current ffmpeg line stays primary.
