# Mixpost Lite (self-hosted social scheduler) — rank #168 overall

- **ID:** `mixpost` · **Type:** Application · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** marketing, reels, publishing-scheduling · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Self-hosted social scheduling (Laravel). Free Lite covers Facebook/X/Mastodon/Bluesky/Pixelfed per repo description; Pro/Enterprise tiers are paid and excluded - no Instagram/TikTok/YouTube in free tier assumed until verified.
- **Official source:** https://github.com/inovector/mixpost
- **License:** AGPL-3.0 (LICENSE.md verified 2026-12-23; 4,064 stars; updated 2026-12-23) · **Commercial rights:** AGPL-3.0 own use; network-service copyleft if offered to others; paid Pro/Enterprise excluded · **Output rights:** Posts are yours
- **License layers:** code=AGPL-3.0 (LICENSE.md verified 2026-12-23; 4,064 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Lite platform set only; platform API quotas/approvals still apply
- **Platforms:** Linux (PHP/Laravel) · **Hardware:** PHP/Laravel + database + queue; footprint unmeasured; no PHP in this VM
- **Install:** UNKNOWN - audit MixpostApp/compose and pin versions first
- **Recommended for:** only if a needed platform is in free Lite and token audit passes
- **Avoid when:** connecting identity accounts before security audit; paying for Pro/Enterprise
- **Known limitations:** free Lite likely lacks Instagram/TikTok/YouTube (our Reel platforms) - verify feature matrix; holds social tokens = takeover impact; paid tiers excluded by owner rule
- **Alternatives:** primary=native platform schedulers (current method) · secondary=postiz (registered, AGPL, wider platforms) · offline=manual posting
- **Fallback:** Native schedulers stay primary. · **Rollback:** Remove instance and revoke connected app tokens.
- **Test results:** Not tested 2026-12-23: needs PHP stack + social OAuth. Compare vs postiz on platform coverage before any install. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
