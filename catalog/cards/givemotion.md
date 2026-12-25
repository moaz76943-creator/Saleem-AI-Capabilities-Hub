# givemotion — rank #67 overall

- **ID:** `givemotion` · **Type:** Tool · **Status:** TESTED · **Score:** 76
- **Domains:** motion-graphics, ready-templates · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** محرك HTML إلى MP4 للوكلاء، MIT، صفر تبعيات، بلوكات/كابشن/فحص/مراجعة مدمجة
- **Official source:** https://github.com/givemotion/givemotion
- **License:** MIT · **Commercial rights:** MIT commercial allowed, no paid tier, no per-render fees · **Output rights:** yours
- **License layers:** code=MIT · weights=n/a · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN - system fonts in test, verify before shipping · service=n/a local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local render only; needs Chrome (own download or GIVEMOTION_CHROME) + ffmpeg
- **Platforms:** Linux, Windows, macOS · **Hardware:** Node 24 tested, ffmpeg, Chrome (reused puppeteer cache in test)
- **Install:** npm install givemotion@0.1.9 (isolated, pin, --ignore-scripts)
- **Recommended for:** قوالب HTML هوك/كابشن إنجليزية كاملة الحجم بلا بوابة موافقة; فحص/مراجعة/تحليل مدمج قبل الرندر الكامل
- **Avoid when:** بديل عن مسار 3D animated-film; رندر ريلز كامل قبل قياس زمن 30-40ث + صوت + كابشن
- **Known limitations:** flat HTML/CSS look - not 3D film quality; young project (0.1.9), single maintainer; render ~1.5fps full-size: 35s Reel ~12min extrapolated, unmeasured; audio mux + karaoke captions block untested; needs Chrome binary
- **Alternatives:** primary=ffmpeg/Manim (current) · secondary=vawe · offline=ffmpeg/Manim
- **Fallback:** Keep Manim/ffmpeg primary; givemotion preferred HTML-template/hook track, vawe secondary. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** TESTED 2026-12-25 isolated: install 2.7MB zero deps; 2s English hook rendered 39.7s -> full 1080x1920 30fps 2.000s h264 ungated (vawe incumbent: 75s -> 540x960 draft, ship gated); frame-checked motion/clipping OK. Audio/captions/full-Reel untested. benchmarks/RESULTS-2026-12-25-givemotion.md · **Security:** MIT source (givemotion/givemotion); zero npm dependencies; no account; no telemetry found in test · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** GIVEMOTION_CHROME=<chrome> npx givemotion render hook.html -o out.mp4; givemotion check/snapshot/review/analyze

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
