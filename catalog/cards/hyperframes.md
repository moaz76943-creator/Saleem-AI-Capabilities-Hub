# HyperFrames — rank #115 overall

- **ID:** `hyperframes` · **Type:** Tool · **Status:** TESTED · **Score:** 70
- **Domains:** ready-templates, reels, video, animation, transitions, viral-reels-makers, top-discovery, motion-graphics · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Official source:** https://github.com/heygen-com/hyperframes
- **License:** Apache-2.0 · **Commercial rights:** Apache-2.0 commercial allowed, no per-render fees · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** npx hyperframes init (isolated, pin version)
- **Recommended for:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Avoid when:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط
- **Known limitations:** يحتاج Node >=22.19 وChrome headless للرندر (غير مختبر عندنا، لا Chrome في البيئة); تثبيت ثقيل نسبياً: 124MB و80ث مقابل ffmpeg المدمج; قوالب/خدمات HeyGen المدفوعة خارج الاستخدام؛ الأساسي Apache-2.0 فقط; دعم RTL العربي في التراكيب غير مقاس
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** TESTED 2026-12-23 isolated /tmp (deleted after): npm install hyperframes@0.10.64 --ignore-scripts 80s, node_modules 124MB; init blank --non-interactive 6.7s; lint 0 errors/0 warnings. Render NOT tested: no Chrome here and puppeteer-core needs one (download not attempted). Score capped 70 until a real render + Arabic RTL composition is measured; ffmpeg xfade stays primary for transitions. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** npm install hyperframes@0.10.64 (isolated, pin) && npx hyperframes init demo -e blank --non-interactive && npx hyperframes lint demo (مجرّب 2026-12-23)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
