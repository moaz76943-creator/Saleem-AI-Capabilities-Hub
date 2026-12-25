# AirLLM — rank #275 overall

- **ID:** `airllm` · **Type:** Library · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** تشغيل نماذج ضخمة على GPU صغير ببث الطبقات من القرص
- **Official source:** https://github.com/lyogavin/airllm
- **License:** Apache-2.0 · **Commercial rights:** see license · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** see limitations
- **Platforms:** Linux · **Hardware:** GPU 4GB+ VRAM, fast NVMe
- **Install:** not installed - rejected by comparison
- **Recommended for:** UNKNOWN
- **Avoid when:** أي استخدام قبل إعادة تقييم موثقة
- **Known limitations:** GPU required; extremely slow per token; double disk
- **Alternatives:** primary=llama-cpp UNDER_REVIEW (CPU quantized) · secondary=UNKNOWN · offline=llama-cpp UNDER_REVIEW (CPU quantized)
- **Fallback:** Use documented alternative. · **Rollback:** Nothing installed.
- **Test results:** REJECTED by comparison 2026-12-24: wider model sizes than llama-cpp (70B on 4GB VRAM) but GPU-required (our env CPU), disk-bound speed (Kimi K3 cited ~292s/token), ~2x checkpoint disk. Quantized CPU route wins on our sample. Conditional revisit only with GPU. benchmarks/RESULTS-2026-12-24-ibrahim-khalil-candidates.md · **Security:** weights license per model separate · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** none

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
