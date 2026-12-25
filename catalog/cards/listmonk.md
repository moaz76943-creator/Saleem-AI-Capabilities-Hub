# listmonk (newsletter/mailing list manager) — rank #206 overall

- **ID:** `listmonk` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** marketing, monetization · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-22
- **What it solves:** Self-hosted newsletter and mailing list manager, single Go binary + Postgres; needs own SMTP for sending.
- **Official source:** https://github.com/knadh/listmonk
- **License:** AGPL-3.0 (LICENSE file verified 2026-12-22; 24,803 stars; updated 2026-12-22) · **Commercial rights:** allowed for own use (AGPL-3.0 network copyleft if offered as service) · **Output rights:** yours
- **License layers:** code=AGPL-3.0 (LICENSE file verified 2026-12-22; 24,803 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** single binary + Postgres; footprint unmeasured
- **Install:** UNKNOWN - verify release checksum/signature and pin version before running any binary; isolated test first
- **Recommended for:** owned-audience newsletter if a list exists
- **Avoid when:** cold outreach lists (spam/reputation/legal risk); running unverified binary
- **Known limitations:** deliverability depends on own SMTP/domain reputation; subscriber data protection duty; no built-in sending service; 2026-12-23 resolved vs bots/motion/skills additions: duplicate/low reels value, reversible
- **Alternatives:** primary=none registered (no newsletter yet) · secondary=Mautic (GPL marketing automation, heavier PHP stack, documented not registered) · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** Not tested: binary not run (unverified code rule) and no SMTP/list yet. Next: checksum-verified isolated install, import synthetic list, test send to own inbox. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
