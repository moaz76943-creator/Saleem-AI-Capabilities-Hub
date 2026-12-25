# llmfit (local LLM hardware fit) — rank #76 overall

- **ID:** `llmfit` · **Type:** Tool · **Status:** TESTED · **Score:** 76
- **Domains:** ai-models, quota-tokens · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Rust CLI/TUI يفحص CPU/RAM/GPU ويرتب آلاف النماذج المحلية حسب الملاءمة والسرعة والجودة والسياق قبل التنزيل.
- **Official source:** https://github.com/AlexsJones/llmfit
- **License:** MIT (LICENSE verified 2026-12-24) · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** recommendations only; model weights keep own licenses
- **License layers:** code=MIT · weights=n/a (catalog only; each model own license) · data=model catalog metadata · audio=n/a · fonts=n/a · service=n/a (local)
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no account, no quotas
- **Platforms:** Linux, macOS, Windows · **Hardware:** CPU only for fit scan
- **Install:** pip install llmfit (isolated venv, pin version) or release binary
- **Recommended for:** choose local model/quant before download; CPU feasibility gate for voice/image models
- **Avoid when:** as proof of real tok/s or model quality
- **Known limitations:** CPU speed estimates rough; verify by running model; catalog freshness depends on releases; does not check model license for you
- **Alternatives:** primary=manual model-card + RAM math · secondary=UNKNOWN · offline=manual model-card + RAM math
- **Fallback:** Manual RAM/quant math remains fallback. · **Rollback:** Remove isolated venv install.
- **Test results:** Isolated venv 2026-12-24: llmfit fit --json returned 16400 models in 2.4s; estimate_basis cpu_constant, confidence estimated (CPU tok/s estimates documented <1/4 of real in external check, treat as ranking not speed proof). Comparison vs manual model-card reading: wider (16400 vs hand-checked few) and measured faster; no incumbent tool registered for this gap. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-31
- **Last activity:** 2026-12-21 · **Example:** llmfit fit --json (tested 2026-12-24: 16400 models ranked in 2.4s on this VM)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
