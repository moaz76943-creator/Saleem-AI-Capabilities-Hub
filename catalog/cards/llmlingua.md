# LLMLingua (prompt/context compression) — rank #185 overall

- **ID:** `llmlingua` · **Type:** Library · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, research, quota-tokens · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** Microsoft prompt compression (LLMLingua/LLMLingua-2/LongLLMLingua): shrink long context before sending to an LLM, claims up to 20x with small loss. 7,132 stars 2026-12-23.
- **Official source:** https://github.com/microsoft/LLMLingua
- **License:** MIT code; weights MIT (xlm-roberta-large) / Apache-2.0 (bert-base-multilingual), commercial allowed (HF model cards verified 2026-12-25) · **Commercial rights:** MIT code; model weights (e.g. LLMLingua-2 checkpoints on HF) need separate license check before any commercial use · **Output rights:** Compressed text derived from your input
- **License layers:** code=MIT code (LICENSE verified 2026-12-23); compressor model weights license NOT yet verified - separate gate · weights=MIT microsoft/llmlingua-2-xlm-roberta-large-meetingbank (559M, 2.2GB) / Apache-2.0 bert-base-multilingual variant; commercial explicitly allowed · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas; needs a small LM checkpoint download
- **Platforms:** Linux (Python, torch) · **Hardware:** CPU possible for small compressor; speed/RAM unmeasured on 4vCPU/8GB
- **Install:** pip pinned in isolated venv; NOT installed - weights license + CPU cost first
- **Recommended for:** token-cost experiments on long non-critical context
- **Avoid when:** contracts, prices, diacritized Arabic, anything where dropped tokens change meaning; before weights license verified
- **Known limitations:** weights license verified 2026-12-25 (was UNKNOWN gate); local test blocked: no torch/onnxruntime in env, 2.2GB weights vs ~1.7GB RAM available - EXPERIMENTAL unscored, no adoption claim; may silently drop critical details (numbers, diacritics) - never compress scripts/numbers without diff check; torch heavy; bert-base variant is the only plausible CPU route here
- **Alternatives:** primary=manual summarization / rg-targeted excerpts (current) · secondary=repomix/code2prompt (registered) for code context · offline=manual excerpting
- **Fallback:** Keep current excerpt/summarize workflow. · **Rollback:** Remove venv + checkpoint; no production dependency.
- **Test results:** benchmarks/RESULTS-2026-12-25-critique-hard-caps.md (license audit section); not run locally · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** compress long research notes/logs before an LLM call; token-cost reduction experiments

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
