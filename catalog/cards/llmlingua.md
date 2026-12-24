# LLMLingua (prompt/context compression) — rank #140 overall

- **ID:** `llmlingua` · **Type:** Library · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, research, quota-tokens · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Microsoft prompt compression (LLMLingua/LLMLingua-2/LongLLMLingua): shrink long context before sending to an LLM, claims up to 20x with small loss. 7,132 stars 2026-12-23.
- **Official source:** https://github.com/microsoft/LLMLingua
- **License:** MIT code (LICENSE verified 2026-12-23); compressor model weights license NOT yet verified - separate gate · **Commercial rights:** MIT code; model weights (e.g. LLMLingua-2 checkpoints on HF) need separate license check before any commercial use · **Output rights:** Compressed text derived from your input
- **License layers:** code=MIT code (LICENSE verified 2026-12-23); compressor model weights license NOT yet verified - separate gate · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas; needs a small LM checkpoint download
- **Platforms:** Linux (Python, torch) · **Hardware:** CPU possible for small compressor; speed/RAM unmeasured on 4vCPU/8GB
- **Install:** pip pinned in isolated venv; NOT installed - weights license + CPU cost first
- **Recommended for:** token-cost experiments on long non-critical context
- **Avoid when:** contracts, prices, diacritized Arabic, anything where dropped tokens change meaning; before weights license verified
- **Known limitations:** weights license unverified; may silently drop critical details (numbers, diacritics); torch heavy
- **Alternatives:** primary=manual summarization / rg-targeted excerpts (current) · secondary=repomix/code2prompt (registered) for code context · offline=manual excerpting
- **Fallback:** Keep current excerpt/summarize workflow. · **Rollback:** Remove venv + checkpoint; no production dependency.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Risk: compression may drop Arabic/diacritics/numbers - must A/B on Arabic sample. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** compress long research notes/logs before an LLM call; token-cost reduction experiments

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
