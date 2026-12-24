# Mautic (marketing automation) — rank #203 overall

- **ID:** `mautic` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** marketing, monetization, audience-analytics · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Self-hosted marketing automation: contacts, segments, campaigns, email. Heavyweight alternative/complement to listmonk for funnel automation.
- **Official source:** https://github.com/mautic/mautic
- **License:** GPL-3.0-or-later (LICENSE.txt verified 2026-12-23; 11,271 stars; updated 2026-12-23) · **Commercial rights:** GPL own use; copyleft on distribution · **Output rights:** Campaigns/contacts data are yours (with consent duties)
- **License layers:** code=GPL-3.0-or-later (LICENSE.txt verified 2026-12-23; 11,271 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; email sending still needs own SMTP + deliverability reputation
- **Platforms:** Linux (PHP) · **Hardware:** PHP + MySQL + cron/queue; heavyweight, footprint unmeasured; no PHP in this VM
- **Install:** UNKNOWN - audit docker-mautic images and pin version+checksum first
- **Recommended for:** multi-step consented funnels IF listmonk is proven insufficient
- **Avoid when:** cold outreach lists; storing contacts without consent basis
- **Known limitations:** heavyweight vs listmonk for simple newsletters; contact data = privacy/security liability; automation does not fix deliverability or consent
- **Alternatives:** primary=listmonk (registered) + manual follow-up (current) · secondary=manual email · offline=listmonk
- **Fallback:** Stay on listmonk/manual until a measured funnel gap exists. · **Rollback:** Export contacts/campaigns, stop instance, delete personal data per retention.
- **Test results:** Not tested 2026-12-23: needs PHP/MySQL/SMTP stack. Next only if listmonk proves insufficient for a real funnel. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
