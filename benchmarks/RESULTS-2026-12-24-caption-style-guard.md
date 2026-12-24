# Caption style guard + scrapling resolution — 2026-12-24 17:26 cycle (captions-rtl)

Capability served: (2) first-2s hook understood instantly + readable karaoke captions; measured by simulation, not viewer data.

## caption_guard.py upgrade (ours, MIT, stdlib)
Gap: ASS karaoke sum was checked, but segment count vs words and the [V4+ Styles]
block were not — a caption could pass while highlight skipped words, font was
unreadable on a phone, or MarginV put it under platform UI (title/buttons).
Added: segments < words = defect; segments > words = warning (syllable karaoke);
0cs segment = defect; Fontsize scaled to 1920 height < 44 = defect; bottom
alignment MarginV scaled < 180 = defect; alignment != 2 = warning.
Simulation: 60 good ASS sets (12 cues each) 0 false-positive sets; planted
small-font, low-margin, 0cs segment, segments<words each detected exactly;
syllable karaoke and top alignment warn only; 720x1280 scaled style passes.
First generator draft produced false CPS alarms (cues too short for word length)
and truncated segment text — generator fixed before judging the guard.
Limit: synthetic; thresholds are production rules, not viewer-measured; sync
against voice and beauty stay human.

## scrapling resolved UNDER_REVIEW -> TESTED 74 narrow
Isolated venv, scrapling 0.5.4 (34MB): Arabic RTL HTML sample, h1 + 2 paragraphs
+ link extracted exactly, 0.8s import+parse. BSD-3-Clause, free local.
Wider than trafilatura (CSS/XPath/adaptive) but trafilatura 84 stays primary for
article extraction; stealth/CAPTCHA-bypass features forbidden in our use,
robots/ToS gate. Copy-paste card fields (category video, ffmpeg fallback) fixed.
