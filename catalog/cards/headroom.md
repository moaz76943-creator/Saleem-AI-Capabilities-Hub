# Headroom (agent context compression) — rank #112 overall

- **ID:** `headroom` · **Type:** Library · **Status:** TESTED · **Score:** 72
- **Domains:** quota-tokens, agent-skills · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** مكتبة/بروكسي/MCP يضغط مخرجات الأدوات والسجلات وJSON قبل وصولها للنموذج محلياً بلا مفتاح API.
- **Official source:** https://github.com/headroomlabs-ai/headroom
- **License:** Apache-2.0 (verified 2026-12-24) · **Commercial rights:** Apache-2.0 allows commercial use · **Output rights:** compressed text keeps input rights
- **License layers:** code=Apache-2.0 · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a (local library; proxy self-hosted)
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local compression, no API key
- **Platforms:** Linux, macOS, Windows · **Hardware:** CPU only
- **Install:** pip install headroom-ai (isolated, pin version)
- **Recommended for:** compress repetitive JSON/log tool outputs in scripts
- **Avoid when:** proxy-wrapping Saleem agents before security audit; prose where meaning loss matters
- **Known limitations:** heavy dependency tree (botocore); proxy/wrap mode intercepts agent traffic - not audited; prose compression little; char count not token count in our test
- **Alternatives:** primary=rg capped output + delta-only discipline · secondary=UNKNOWN · offline=rg capped output
- **Fallback:** Keep capped rg/delta discipline; compression is additive. · **Rollback:** Remove isolated install; never wrap production agent without audit.
- **Test results:** Isolated install 2026-12-24 (wheel 16MB + heavy deps botocore etc): repetitive JSON 200 rows 12290 chars -> 6591 chars (-46%) with rows preserved as compact table. Comparison vs our rg/delta-only discipline: wider (compresses any tool output/JSON/logs, not just search) but adds heavy dependency tree and proxy interception risk; adopt library mode only, not proxy wrap, until audited. Vendor claim 21-57% agent scenarios, 90%+ repeated JSON - our sample -46% chars, direction confirmed, magnitude lower. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-31
- **Last activity:** 2026-12-10 · **Example:** from headroom import compress; compress(messages) (tested 2026-12-24)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
