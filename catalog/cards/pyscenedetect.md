# PySceneDetect (scene cut detection) — rank #18 overall

- **ID:** `pyscenedetect` · **Type:** Library · **Status:** TESTED · **Score:** 82
- **Domains:** reels, video, engineering, editing, video-reverse-engineering, hooks, simulation, reels-critique-repair · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Python/OpenCV scene cut and transition detection; finds shot boundaries and long static segments in rendered videos.
- **Official source:** https://github.com/Breakthrough/PySceneDetect
- **License:** BSD-3-Clause (LICENSE verified 2026-12-22; 5,869 stars) · **Commercial rights:** allowed (BSD-3-Clause) · **Output rights:** yours (analyzed video keeps its own rights)
- **License layers:** code=BSD-3-Clause (LICENSE verified 2026-12-22; 5,869 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU-only; isolated venv 371MB measured (OpenCV heavy)
- **Install:** pip install scenedetect==0.7.4 in isolated venv (tested); pin version+hash for production
- **Recommended for:** Reel QA: detect dry cuts / over-long static shots; verify visual change cadence before publishing
- **Avoid when:** as sole quality gate (motion quality still needs human/model review)
- **Known limitations:** 371MB venv (OpenCV) - heavy for a QA step; threshold tuning needed for fades/motion-heavy scenes; synthetic test only so far
- **Alternatives:** primary=ffmpeg scene filter (already registered) · secondary=manual contact-sheet review · offline=itself (fully offline)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** 2026-12-22 isolated venv: synthetic 6s 320x568 video with cuts at 2s/4s detected exactly as (0-2,2-4,4-6) in ~9s wall incl. import; venv 371MB. No real-Reel A/B vs current QA yet, hence TESTED not APPROVED. · **Security:** SECURITY_REVIEWED (local file analysis only; never feed untrusted paths blindly) · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** scenedetect -i reel.mp4 detect-content list-scenes (مجرّب venv معزول 2026-12-22)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
