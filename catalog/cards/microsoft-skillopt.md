# Microsoft SkillOpt — rank #155 overall

- **ID:** `microsoft-skillopt` · **Type:** Framework · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** agent-skills, simulation, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** محسن مهارات وكلاء نصي من Microsoft: تعديلات مدفوعة بالمسارات وبوابات تحقق تنتج best_skill.md، بلا تغيير أوزان النموذج
- **Official source:** https://github.com/microsoft/SkillOpt
- **License:** MIT · **Commercial rights:** MIT code; model API usage separate and may cost · **Output rights:** yours (skill text)
- **License layers:** code=MIT · weights=none · data=none · audio=none · fonts=none · service=model API separate, may cost
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** needs LLM rollouts; free quota only for us
- **Platforms:** Linux (Python 3.10+) · **Hardware:** light CPU; model calls external
- **Install:** not installed; isolated test pending
- **Recommended for:** تحسين مهارة واحدة ببوابة تحقق قبل الاعتماد
- **Avoid when:** بمفاتيح مدفوعة أو بلا مجموعة تحقق
- **Known limitations:** MIT code, but each training epoch consumes model API calls - paid/quota cost in default use, excluded; local-model-only path quality and CPU cost unmeasured; no code executed in audit; vendor benchmark gains unverified on our skills; never auto-apply a trained skill without held-out gate + owner rules
- **Alternatives:** primary=Qubot nightly/weekly loops (ours) · secondary=manual skill editing with validation · offline=manual
- **Fallback:** keep Qubot loops. · **Rollback:** remove registry entry; nothing installed.
- **Test results:** Connector source audit only 2026-12-25 @6f3f8ca (README SHA f527557), no code executed, no score: MIT skill-training framework (epochs/batch/validation gate, skillopt-sleep nightly CLI); every epoch spends model calls, so not truly free in our use unless a local model drives it - local-model quality/CPU unmeasured and vendor gains unverified here. Our simulate.py + critique caps stay primary. Revisit only with an isolated local-model-only trial on one of our skills, quota-budgeted, held-out validation gate, measured before/after. · **Security:** DOCUMENTED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-25 · **Example:** UNKNOWN - not tested yet; local-model-only trial required before any use

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
