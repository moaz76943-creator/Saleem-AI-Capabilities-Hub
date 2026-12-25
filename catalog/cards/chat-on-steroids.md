# Chat On Steroids — rank #270 overall

- **ID:** `chat-on-steroids` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** agent-skills, mcp · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** جسر MCP محلي MIT يربط ChatGPT بملفات/طرفية/سطح مكتب/متصفح عبر نفق وإضافة تراقب واجهة المحادثة.
- **Official source:** https://github.com/totec448-spec/chat-on-steroids
- **License:** MIT (documented) · **Commercial rights:** code MIT; requires ChatGPT plan with custom MCP apps - paid/quota separate · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=n/a · data=UNKNOWN · audio=n/a · fonts=n/a · service=ChatGPT plan required
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux · **Hardware:** Electron desktop + Chrome 125+
- **Install:** DO NOT INSTALL: documented rejection 2026-12-24
- **Recommended for:** UNKNOWN
- **Avoid when:** exposing local shell/desktop to cloud chat; automating provider UI
- **Known limitations:** not a public ChatGPT automation API (own README); plan-dependent custom MCP availability; narrower and riskier than Muse native file/shell/browser tools already ours
- **Alternatives:** primary=Muse native tools + MCP SDKs TESTED (current) · secondary=ChatGPT Astra consultation in fixed browser (current) · offline=local Muse work (current)
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-ahmedyahia6-candidates.md (documented comparison, no install) · **Security:** REJECTED: tunnel exposing shell/desktop + UI automation of provider + unsigned beta = account/security risk · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** UNKNOWN - not installed; comparison vs Muse native tools in benchmark

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
