# GitReverse (repo to prompt) — rank #305 overall

- **ID:** `gitreverse` · **Type:** Service · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** engineering, research · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** يحول repo عام إلى prompt قصير من metadata وشجرة جذر عمق1 وREADME فقط، بلا قراءة كود.
- **Official source:** https://github.com/filiksyos/gitreverse
- **License:** MIT+NO CLAUDE (MITNC-1.0) non-standard flow-down (LICENSE verified in clone 2026-12-24) · **Commercial rights:** restricted non-standard license; excluded-party/flow-down terms - not adopted · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MITNC-1.0 restricted · weights=n/a · data=README/metadata to external LLM · audio=n/a · fonts=n/a · service=hosted free
- **Cost:** FREE_LIMITED · **Limits:** hosted free; self-host needs LLM key
- **Platforms:** Web · **Hardware:** browser only
- **Install:** do not install; documented rejection 2026-12-24
- **Recommended for:** UNKNOWN
- **Avoid when:** any adoption under MITNC terms; recreating product from prompt without license check
- **Known limitations:** never reads code: recreates pitch not product; MITNC-1.0 flow-down restrictions; self-host needs paid/quota LLM key
- **Alternatives:** primary=clone+rg/tokei then write prompt ourselves (deeper, free) · secondary=GitIngest local digest TESTED 74 · offline=clone+rg
- **Fallback:** Keep clone+rg method. · **Rollback:** Nothing installed.
- **Test results:** benchmarks/RESULTS-2026-12-24-github-tricks.md (license read in clone; README-only shallowness vs clone+rg) · **Security:** REJECTED: non-standard restrictive license + shallow README-only output + external LLM · **Next review:** 2026-12-31
- **Last activity:** 2026-12-23 · **Example:** none - rejected before use

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
