# Film Scene Method (ours) — rank #25 overall

- **ID:** `film-scene-method` · **Type:** Agent Skill · **Status:** TESTED · **Score:** 80
- **Domains:** agent-skills, ready-templates, simulation, reels-critique-repair, video-generation · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** مهارتنا الأصلية: خطة مشهد قبل الصرف ومراجع @ ثابتة ومعاينة رمادية وتشخيص أقل تغيير ببدائل مجانية
- **Official source:** skills/reels/film-scene-method
- **License:** MIT (original content of this repository) · **Commercial rights:** allowed (MIT, original) · **Output rights:** UNKNOWN
- **License layers:** code=MIT original · weights=none · data=none · audio=none · fonts=none · service=none local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** scripts/install_skill.py film-scene-method --platform <p> --apply
- **Recommended for:** مهارتنا الأصلية: خطة مشهد قبل الصرف ومراجع @ ثابتة ومعاينة رمادية وتشخيص أقل تغيير ببدائل مجانية
- **Avoid when:** درجة بروكسي محاكاة 6ث لا احتفاظ جمهور; لا توليد مدفوع ولا نسخ نص مهارات Higgsfield
- **Known limitations:** درجة بروكسي محاكاة 6ث لا احتفاظ جمهور; لا توليد مدفوع ولا نسخ نص مهارات Higgsfield
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-23-higgsfield-fb.md: plan validator good ok, bad 4 errors caught; grey previz proxy 55 vs static 35 · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** python3 skills/reels/film-scene-method/scripts/scene_method.py plan.json (مجرّب 2026-12-23)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
