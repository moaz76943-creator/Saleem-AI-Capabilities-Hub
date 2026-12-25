# vawe (@vawe/cli) — rank #101 overall

- **ID:** `vawe` · **Type:** Tool · **Status:** TESTED · **Score:** 74
- **Domains:** motion-graphics, ready-templates · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** إطار HTML صفحة واحدة إلى MP4 حتمي للوكلاء، Apache-2.0، مهارات وفحوص قياس مدمجة
- **Official source:** https://github.com/vawe-hq/vawe
- **License:** Apache-2.0 · **Commercial rights:** Apache-2.0 commercial allowed, no paid tier, no per-render fees · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=n/a · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN - scaffold Manrope, verify before shipping · service=n/a local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local render only, no distributed rendering
- **Platforms:** Linux, Windows, macOS · **Hardware:** Node 22+, ffmpeg on PATH, headless Chrome (~413MB puppeteer cache measured)
- **Install:** npm install @vawe/cli@2.0.1 (isolated, pin)
- **Recommended for:** قوالب HTML/CSS/Web Animations/three.js لقطات هوك وموشن، عربية RTL سليمة في Chrome; فحوص قياس مدمجة (حجم نص/إيزنق) قبل الرندر الكامل
- **Avoid when:** بديل عن Manim للرسوم التوضيحية حتى اختبار ship كامل الحجم + صوت + كابشن; رندر سريع متكرر: 75ث لمسودة ثانيتين
- **Known limitations:** draft render slow: 75s for 2s half-size incl. checks; ship gated by critique+owner approval (friction vs our pipeline); young project, public since 2026-09-16, single maintainer org; full-size 1080x1920 + audio + karaoke captions untested; opinionated scaffold/brief workflow
- **Alternatives:** primary=ffmpeg/Manim (current) · secondary=HyperFrames · offline=ffmpeg/Manim
- **Fallback:** Keep Manim/ffmpeg primary; vawe optional HTML/CSS/three.js template track only. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** TESTED 2026-12-24 isolated, same 2s Arabic hook sample as Revideo: install 62MB/38s; dev draft rendered 75s -> 540x960 30fps 2.0s h264; Arabic RTL shaping correct visually (frame checked); built-in measured advice (readable-text-size, named-eases, type-setting). Ship (full-size) NOT tested: gated by fresh critique + owner approval. Benchmarks/RESULTS-2026-12-24-vawe-revideo.md · **Security:** Apache-2.0 source (vawe-hq/vawe); deps puppeteer-core/@puppeteer/browsers/zod/MCP SDK; no account, no telemetry found in test · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** npx vawe new hook --request "..." --defaults; npx vawe dev films/hook/page.html (draft 540x960 30fps)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
