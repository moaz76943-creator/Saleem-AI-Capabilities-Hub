# OpenSRE (Tracer-Cloud) — rank #268 overall

- **ID:** `opensre` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** engineering, automation · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** وكيل SRE مفتوح لتشخيص فشل CI/CD والحوادث، ألفا
- **Official source:** https://github.com/Tracer-Cloud/opensre
- **License:** Apache-2.0 · **Commercial rights:** see license · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** see limitations
- **Platforms:** Linux · **Hardware:** Python 3.12, many deps
- **Install:** not installed - rejected by comparison
- **Recommended for:** UNKNOWN
- **Avoid when:** أي استخدام قبل إعادة تقييم موثقة
- **Known limitations:** public alpha; LLM key/Ollama required; telemetry opt-out; no use case here
- **Alternatives:** primary=problem-solutions log + cron reports (ours) · secondary=UNKNOWN · offline=problem-solutions log + cron reports (ours)
- **Fallback:** Use documented alternative. · **Rollback:** Nothing installed.
- **Test results:** REJECTED by comparison 2026-12-24: wider incident automation than our log/cron, but public alpha v0.1 unstable APIs, needs LLM provider key or Ollama + repo/observability access, telemetry/Sentry opt-out, and we have no failing CI/production to diagnose. Name collides with swapnildahiphale/OpenSRE. benchmarks/RESULTS-2026-12-24-ibrahim-khalil-candidates.md · **Security:** repo + infra credentials scope; telemetry opt-out · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** none

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
