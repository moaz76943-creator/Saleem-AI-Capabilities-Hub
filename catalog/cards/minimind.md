# MiniMind — rank #282 overall

- **ID:** `minimind` · **Type:** Model · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** تدريب نموذج لغة 64M من الصفر بـPyTorch، تعليمي
- **Official source:** https://raw.githubusercontent.com/jingyaogong/minimind/master/README_en.md
- **License:** Apache-2.0 · **Commercial rights:** see license · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** see limitations
- **Platforms:** Linux · **Hardware:** NVIDIA GPU for training
- **Install:** not installed - rejected by comparison
- **Recommended for:** UNKNOWN
- **Avoid when:** أي استخدام قبل إعادة تقييم موثقة
- **Known limitations:** GPU training; 64M toy quality; no Arabic; torch.load checkpoints: own/trusted weights only
- **Alternatives:** primary=qwen3-4b UNDER_REVIEW + llama-cpp UNDER_REVIEW · secondary=UNKNOWN · offline=qwen3-4b UNDER_REVIEW + llama-cpp UNDER_REVIEW
- **Fallback:** Use documented alternative. · **Rollback:** Nothing installed.
- **Test results:** REJECTED by comparison 2026-12-24: full training pipeline wider than llama-cpp inference, but needs NVIDIA GPU (our env CPU), 64M toy hallucinates per own README, Chinese-centric data, no Arabic. Conditional revisit only if GPU arrives. benchmarks/RESULTS-2026-12-24-ibrahim-khalil-candidates.md · **Security:** checkpoint loading risk documented · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** none

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
