# FFmpeg — rank #1 overall

- **ID:** `ffmpeg` · **Type:** Tool · **Status:** TESTED · **Score:** 90
- **Domains:** reels, video, animation, editing, video-reverse-engineering, hooks, transitions, sfx-clean, simulation, reels-critique-repair, viral-reels-makers, top-discovery · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Video/audio editing engine: cut, merge, filters, loudnorm, captions burn-in, frame/scene analysis, rendering. Core of Reels production and reverse-engineering.
- **Official source:** https://ffmpeg.org
- **License:** LGPL-2.1+ / GPL depending on build configuration - verify your build · **Commercial rights:** UNKNOWN · **Output rights:** UNKNOWN
- **License layers:** code=LGPL-2.1+ / GPL depending on build configuration - verify your build · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN
- **Recommended for:** render/export; frame analysis
- **Avoid when:** UNKNOWN
- **Known limitations:** license depends on enabled components; 2026-12-23 critique: loudness null on fully silent sample; freeze/silence/scene detection correct
- **Alternatives:** primary=UNKNOWN · secondary=UNKNOWN · offline=UNKNOWN
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** FFmpeg 9.1 local verified; used in analyzer+production renders. License depends on build (LGPL/GPL) - check build flags before redistribution. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** ffmpeg -i in.mp4 -vf scale=1080:1920 -c:a aac out.mp4 (مجرّب محلياً 2026-12-23: توليد lavfi 270x480 نجح exit 0)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
