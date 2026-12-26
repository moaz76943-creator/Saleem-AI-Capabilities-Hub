# changedetection.io (website change monitoring) — rank #171 overall

- **ID:** `changedetection-io` · **Type:** Service · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** research, productivity, bots · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Self-hosted website change detection: watch pages (price, restock, policy, competitor, license/pricing pages) with diffs and notifications; optional headless browser fetch.
- **Official source:** https://github.com/dgtlmoon/changedetection.io
- **License:** Apache-2.0 (verified 2026-12-23; 36,662 stars 2026-12-26) · **Commercial rights:** Apache-2.0 code; SaaS plan exists but self-hosted is fully free - never activate paid plan · **Output rights:** Diffs/alerts are yours
- **License layers:** code=Apache-2.0 (verified 2026-12-23; 36,662 stars 2026-12-26) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; poll intervals must respect target sites
- **Platforms:** Linux (Python/Docker) · **Hardware:** light Python service; headless Chrome fetcher heavier if enabled
- **Install:** pip/Docker pinned version in isolated env; not installed yet - audit deps first
- **Recommended for:** monitor license/pricing/quota changes of registered tools; competitor/store page change alerts
- **Avoid when:** high-frequency polling of third-party sites; storing notification credentials in public files
- **Known limitations:** JS-heavy pages need browser fetcher (heavier); alert noise tuning needed; SaaS upsell in UI - stay self-hosted
- **Alternatives:** primary=manual re-checks / cron + trafilatura diff (current) · secondary=miniflux RSS (registered) · offline=none
- **Fallback:** Cron fetch + text diff with trafilatura. · **Rollback:** Stop service, delete datastore; watch list is exportable text/JSON.
- **Test results:** EXPERIMENTAL unscored 2026-12-26: connector audit only, no code executed (36,662 stars, HEAD 6cda281 2026-12-25 dependabot regex bump, Apache-2.0, SaaS plan exists - self-hosted only, never activate paid). Long-running service holding notification credentials + outbound polling of third-party pages: install/deps/network unmeasured here; cron fetch + trafilatura text-diff stays primary. Retest pinned isolated against a local test page: detect planted change, verify no external calls beyond target, respect poll intervals. Excellent tool, kept not removed for non-use. Evidence benchmarks/RESULTS-2026-12-26-simulation-black-segment.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-25 · **Example:** watch a pricing/license page, alert on text diff

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
