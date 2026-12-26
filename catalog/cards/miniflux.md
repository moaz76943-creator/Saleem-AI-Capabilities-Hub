# Miniflux (RSS feed reader) — rank #196 overall

- **ID:** `miniflux` · **Type:** Service · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** research, productivity · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Minimalist self-hosted RSS/Atom reader (Go + PostgreSQL): follow blogs, releases, channels as feeds instead of manual checking.
- **Official source:** https://github.com/miniflux/v2
- **License:** Apache-2.0 (verified 2026-12-23; 10,074 stars 2026-12-26) · **Commercial rights:** Apache-2.0 code; hosted service exists - self-host only · **Output rights:** Feed data yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; poll politely
- **Platforms:** Linux (Go binary + PostgreSQL) · **Hardware:** light Go service + Postgres
- **Install:** pinned binary + local Postgres; not installed
- **Recommended for:** release/news monitoring for registered tools; learning-content feeds
- **Avoid when:** storing credentials publicly
- **Known limitations:** needs PostgreSQL (no SQLite mode); hosted service is paid - self-hosted only; many platforms killed RSS (YouTube channels still expose feeds); credential-holding service: admin password + feed URLs, keep local-only
- **Alternatives:** primary=manual checks (current) · secondary=changedetection-io (registered) · offline=none
- **Fallback:** Manual/cron checks. · **Rollback:** Stop service, drop DB; OPML export keeps feed list.
- **Test results:** EXPERIMENTAL unscored 2026-12-26: live web audit only, no code executed (10,074 stars, Apache-2.0, latest release 2.3.7 2026-12-24, Go single binary + PostgreSQL). No PostgreSQL/Go runtime measured here, so feed fetch/refresh cost unmeasured; hosted miniflux.app service excluded (paid), self-hosted only. Cron + trafilatura feed checks stay primary; retest with isolated PostgreSQL on real release/channel feeds before any score. Excellent tool not removed for non-use. · **Security:** UNDER_REVIEW · **Next review:** 2027-01-09
- **Last activity:** 2026-12-24 · **Example:** follow tool release feeds, Arabic/German learning blogs, competitor blogs

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
