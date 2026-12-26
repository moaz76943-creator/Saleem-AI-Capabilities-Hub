# Reel Studio — rank #121 overall

- **ID:** `reel-studio` · **Type:** Agent Skill · **Status:** TESTED · **Score:** 70
- **Domains:** agent-skills, reels, ready-templates, viral-reels-makers · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** مهارة عربية: شرح/حلقة إلى ريلز بكابشن عربي وموشن يوضح الفكرة
- **Official source:** https://github.com/mohamedabdou-ai/reel-studio
- **License:** Apache-2.0 (182 stars verified 2026-12-23) · **Commercial rights:** allowed (Apache-2.0 own code); Remotion engine license separate (free small team, company license >=4 people); third-party kits own licenses in third-party/*/LICENSE* · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 · engine=Remotion proprietary, free <=3 people, company license >=4 · setup_downloads=Node MIT / Git GPL-2.0 / ffmpeg GPL-3.0, SHA-256 pinned, not run · third_party=motion kits/icons/emoji separate licenses in third-party/ · audio=music features exist - must stay OFF per owner rule; SFX kits separate · weights=UNKNOWN - no model weights in repo; transcription model separate, verify before use · data=UNKNOWN - verify before in-app/commercial use · fonts=third-party fonts separate licenses, verify per font · service=local only; no paid service required for tested part
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** Isolated clone only; do NOT run setup (downloads Windows tools) without audit; pure node:test suites run with no install
- **Recommended for:** دراسة قالب ريلز عربي
- **Avoid when:** تدقيق سكربتات قبل تثبيت
- **Known limitations:** محرك Remotion: ترخيص شركة من 4 أشخاص، مجاني لفريقنا الصغير فقط; ميزات موسيقى موجودة — إبقاؤها مطفأة دائماً بقاعدة المالك; setup موجه Windows وينزّل أدوات — لا تشغيل بلا تدقيق; رندر كامل غير مختبر؛ المختبر فحص نص عربي فقط; مشروع صغير (182 نجمة عند التوثيق)
- **Alternatives:** primary=our templates + libass · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-beat-plan.md: isolated shallow clone 60MB, text-check 7/7 in 0.74s; full render untested · **Security:** SECURITY_REVIEWED narrow: read LICENSE/NOTICE/versions.lock (SHA-256 pinned downloads), ran only stdlib node:test suite in /tmp, no setup/install/network code executed; deleted after test · **Next review:** 2026-12-29
- **Last activity:** 2026-12-19 · **Example:** node --test tests/text-check.test.mjs (7/7 pass 2026-12-24, no install): Arabic on-screen text must be subsequence of spoken words, tashkeel-insensitive

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
