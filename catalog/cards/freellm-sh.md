# freellm.sh / FreeLLM gateway — rank #250 overall

- **ID:** `freellm-sh` · **Type:** Service · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** quota-tokens, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** بوابة OpenAI-compatible تجمع الطبقات المجانية لعشرة مزودين (Groq/Gemini/NVIDIA/OpenRouter وغيرها) بمفاتيح المستخدم وتدوير عند حد المعدل.
- **Official source:** https://github.com/Devansh-365/freellm
- **License:** MIT (documented) · **Commercial rights:** code MIT; provider free-tier terms govern routed calls · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=n/a · data=UNKNOWN · audio=n/a · fonts=n/a · service=provider free tiers
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux · **Hardware:** Node/Docker local gateway
- **Install:** DO NOT INSTALL for quota aggregation; documented rejection 2026-12-24
- **Recommended for:** UNKNOWN
- **Avoid when:** aggregating free tiers; rotating keys to bypass rate limits
- **Known limitations:** same banned pattern as freellmapi (87 providers) and omniroute (290+ claimed); 10 providers = narrower than both rejected predecessors, no new advantage; multi-key rotation risks provider ToS/account closure
- **Alternatives:** primary=single approved provider quota + fallback map (current) · secondary=OpenRouter last-resort capped (current) · offline=local models where proven
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-ahmedyahia6-candidates.md (documented comparison, no install) · **Security:** REJECTED: key-vault surface + quota-aggregation pattern banned twice before · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** UNKNOWN - not installed; comparison vs freellmapi/omniroute REJECTED in benchmark

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
