# Video Shotcraft — rank #174 overall

- **ID:** `video-shotcraft` · **Type:** Agent Skill · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** agent-skills, ready-templates, motion-graphics · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** بطاقات وصفات لقطات وقوالب إعلان منتج سينمائي في Remotion
- **Official source:** https://github.com/Vincentwei1021/video-shotcraft
- **License:** Apache-2.0 (documented 2026-12-23; renders with Remotion, company license from 4 people) · **Commercial rights:** commercial=UNKNOWN · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 (documented 2026-12-23; renders with Remotion, company license from 4 people) · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN
- **Cost:** FREE_LIMITED · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN - audit official source, isolated pinned install + checksum before any run (copy-paste wrong-tool command removed 2026-12-25)
- **Recommended for:** بطاقات وصفات لقطات وقوالب إعلان منتج سينمائي في Remotion
- **Avoid when:** Remotion ترخيص شركة من 4 أشخاص؛ طبقة ترخيص فوق Apache-2.0; BGM مضمّن (موسيقى محظورة) + إعلان منتج أفقي 1920x1080 لا ريلز علمي عمودي; المحرك غير معتمد؛ الدرس فقط: بطاقات وصفات لقطات مسمّاة طُبقت في beat_plan
- **Known limitations:** Remotion ترخيص شركة من 4 أشخاص؛ طبقة ترخيص فوق Apache-2.0; BGM مضمّن (موسيقى محظورة) + إعلان منتج أفقي 1920x1080 لا ريلز علمي عمودي; المحرك غير معتمد؛ الدرس فقط: بطاقات وصفات لقطات مسمّاة طُبقت في beat_plan
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Resolved 2026-12-25 templates cycle, method only, unscored, no code executed: engine NOT adopted (Remotion company-license layer + bundled BGM music banned + 1920x1080 product-promo + Freesound downloads); shot-recipe-card lesson applied independently as beat_plan shot-diversity gate, planted head-to-head old PASS 4/4 monotony -> new FAIL 4/4, varied+legacy PASS. benchmarks/RESULTS-2026-12-25-shot-recipe.md · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN - not tested as-is

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
