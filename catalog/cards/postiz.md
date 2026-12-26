# Postiz (social media scheduling) — rank #174 overall

- **ID:** `postiz` · **Type:** Application · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** marketing, reels, publishing-scheduling · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** Self-hosted social media scheduling for many platforms, with CLI/MCP/agent features; cloud/hosted plans are paid and excluded.
- **Official source:** https://github.com/gitroomhq/postiz-app
- **License:** AGPL-3.0 (LICENSE file verified 2026-12-22; 44,323 stars; updated 2026-12-22) · **Commercial rights:** allowed for own use (AGPL-3.0: network-service copyleft if offered to others; hosted cloud is paid, excluded) · **Output rights:** yours
- **License layers:** code=AGPL-3.0 (LICENSE file verified 2026-12-22; 44,323 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** self-hosted server stack (Next.js+Postgres+Redis); footprint unmeasured on 4vCPU/8GB
- **Install:** UNKNOWN - audit compose/images and pin versions first; isolated test with throwaway accounts only, never identity accounts before security review
- **Recommended for:** evaluating unified scheduling IF token-storage audit passes
- **Avoid when:** connecting identity accounts before security audit; paying for cloud/hosted plan
- **Known limitations:** holds social account tokens = breach impact is account takeover; AGPL copyleft; platform API quotas/approvals per network still apply; cloud version paid - excluded by owner rule; TikTok: self-hosted = own developer app; unaudited Direct Post is SELF_ONLY/private-account/5-users-per-24h and TikTok Content Sharing Guidelines mark internal utility tools for own accounts NOT acceptable for audit - public TikTok scheduling via Postiz/Mixpost/own app is closed (verified 2026-12-24); YouTube: unaudited-project private lock lifted 2026-11-02, 100 uploads/day own bucket - API scheduling viable; Facebook own Page works in app Development Mode/Standard Access without App Review - heavy Postiz stack not needed for either
- **Alternatives:** primary=native platform schedulers (current method) · secondary=manual posting · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** EXPERIMENTAL unscored 2026-12-25 (23:26 simulation cycle): connector HEAD 326cae9 active 2026-12-23 (billing/MCP work, paid cloud excluded); 2026-12-24 platform audit stands - TikTok self-hosted route closed for internal tools, YouTube/Facebook own-account APIs viable without it, token custody = account-takeover impact, AGPL external only, self-host stack (Next.js+Postgres+Redis) unmeasured on 4vCPU/8GB. Native scheduling + slot_planner + schedule_gate stays primary; revisit only if channel count outgrows native routes, then isolated throwaway-account test before any score. No code executed. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-31
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
