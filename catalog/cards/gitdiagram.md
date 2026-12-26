# GitDiagram (repo architecture diagram) — rank #110 overall

- **ID:** `gitdiagram` · **Type:** Service · **Status:** TESTED · **Score:** 72
- **Domains:** engineering, research · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** يرسم مخطط بنية تفاعلي Mermaid لأي repo عام من الشجرة وREADME وعينة ملفات، مع Markdown وMCP للوكلاء.
- **Official source:** https://github.com/ahmedkhaleel2004/gitdiagram
- **License:** MIT (LICENSE verified in clone 2026-12-24) · **Commercial rights:** allowed (MIT code); hosted generation free within shared daily limit then own API key · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT · weights=n/a (external model) · data=public repo sample to external AI · audio=n/a · fonts=n/a · service=hosted free daily limit
- **Cost:** FREE_OPEN_SOURCE_HOSTED · **Limits:** hosted free shared daily limit; public repos only for us; private token route forbidden
- **Platforms:** Web · **Hardware:** browser only
- **Install:** none hosted (gitdiagram.com/owner/repo, .md, MCP); self-host needs Bun+AI/R2/Redis keys
- **Recommended for:** first architecture map of unfamiliar public repo; Mermaid source for docs after verification
- **Avoid when:** private repos/token; as documentation evidence without code check
- **Known limitations:** AI overview from sampled files: misses/simplifies; stale diagrams measured (parser.py gone); daily free limit then own key; private route needs token - forbidden
- **Alternatives:** primary=tokei+rg+fd local structure (accurate, no diagram) · secondary=DeepWiki (closed, wider docs, wait queue) · offline=manual Mermaid from tokei/rg
- **Fallback:** Verify every diagram claim against code with rg. · **Rollback:** Stop using hosted page; nothing installed.
- **Test results:** benchmarks/RESULTS-2026-12-24-github-tricks.md (click diagram drawn 2026-11-22; stale parser.py reference measured vs 2026-12-09 clone) · **Security:** REVIEWED narrow: MIT source; hosted sends public-repo sample to external model; private/token route excluded · **Next review:** 2026-12-31
- **Last activity:** 2026-12-22 · **Example:** gitdiagram.com/pallets/click (tested 2026-12-24: 20 components, 25 connections, file-linked)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
