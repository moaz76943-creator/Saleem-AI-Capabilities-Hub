# Microsoft SkillOpt — rank #148 overall

- **ID:** `microsoft-skillopt` · **Type:** Framework · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** agent-skills, simulation, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** محسن مهارات وكلاء نصي من Microsoft: تعديلات مدفوعة بالمسارات وبوابات تحقق تنتج best_skill.md، بلا تغيير أوزان النموذج
- **Official source:** https://github.com/microsoft/SkillOpt
- **License:** MIT · **Commercial rights:** MIT code; model API usage separate and may cost · **Output rights:** yours (skill text)
- **License layers:** code=MIT · weights=none · data=none · audio=none · fonts=none · service=model API separate, may cost
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** needs LLM rollouts; free quota only for us
- **Platforms:** Linux (Python 3.10+) · **Hardware:** light CPU; model calls external
- **Install:** not installed; isolated test pending
- **Recommended for:** تحسين مهارة واحدة ببوابة تحقق قبل الاعتماد
- **Avoid when:** بمفاتيح مدفوعة أو بلا مجموعة تحقق
- **Known limitations:** يستهلك نداءات نموذج; مكاسب البائع غير مؤكدة عندنا; لم يُختبر بعد
- **Alternatives:** primary=Qubot nightly/weekly loops (ours) · secondary=manual skill editing with validation · offline=manual
- **Fallback:** keep Qubot loops. · **Rollback:** remove registry entry; nothing installed.
- **Test results:** none yet; execution-risk check blocked running cloned code 2026-12-24, documented only · **Security:** DOCUMENTED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** pending isolated test with free quota on one of our skills

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
