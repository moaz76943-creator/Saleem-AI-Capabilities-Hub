# Shlink (self-hosted URL shortener + visit stats) — rank #183 overall

- **ID:** `shlink` · **Type:** Application · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** marketing, monetization, audience-analytics · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Self-hosted URL shortener with REST API and visit statistics; own domain short links for campaigns/outreach instead of third-party shorteners.
- **Official source:** https://github.com/getshlink/shlink
- **License:** MIT (verified 2026-12-23; re-checked 2026-12-26: 5,499 stars, HEAD 010f459 2026-12-20) · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** Links/stats are yours
- **License layers:** code=MIT (verified 2026-12-23; HEAD 010f459 2026-12-20) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; needs own domain + HTTPS to be trustworthy
- **Platforms:** Linux (PHP) · **Hardware:** PHP + database (SQLite/MySQL/Postgres); footprint unmeasured; no PHP in this VM
- **Install:** UNKNOWN - audit release/docker image and pin version+checksum first; private instance, registration closed
- **Recommended for:** campaign link stats on own domain IF deliverability test passes
- **Avoid when:** cold outreach email before spam-flag testing; open public shortening
- **Known limitations:** public short links can be flagged as spam in outreach email - may hurt deliverability vs plain URLs; visitor stats are personal data - retention/privacy duties; needs domain/HTTPS upkeep
- **Alternatives:** primary=plain full URLs with UTM parameters (current) · secondary=platform-native links · offline=UTM parameters in plain URLs
- **Fallback:** Plain UTM URLs remain primary until Shlink proves deliverability-safe. · **Rollback:** Stop instance; published short links would break - keep redirects exported.
- **Test results:** EXPERIMENTAL unscored 2026-12-26: connector audit only, no code executed (5,499 stars, HEAD 010f459 'Drop support for PHP 8.4' 2026-12-20, MIT). No PHP in this VM, so redirect/stats/external-calls unmeasured; plain full URLs with UTM stay primary. Retest with pinned PHP 8.5+ stack isolated: create link, verify redirect + stats + no external calls; short links in outreach risk spam flags, visitor stats are personal data. Excellent tool, kept not removed for non-use. Evidence benchmarks/RESULTS-2026-12-26-top-discovery-watermark-card-gate.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-20 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
