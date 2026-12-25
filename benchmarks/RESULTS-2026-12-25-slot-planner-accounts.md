# Scheduling axis — slot_planner account-registry gate v1.2.0 — 2026-12-25 04:44

Library first: slot_planner TESTED 80 (v1.1.0 >80 + English-only),
schedule_gate fail-closed per identity/platform, postiz UNDER_REVIEW,
mixpost DEPRECATED. Gap found by reading both: schedule_gate rejects
blocked/unverified/unknown identity+platform per card, but slot_planner
accepted ANY platform string. Planner/gate disagreement = wasted slots
and an executor sent to schedule on blocked accounts.

Live search (GitHub, 2026-12-25): two schedulers not in the registry —
- Matthew-Selvam/Open-Dispatch (MIT, created 2026-05-03, 10 platforms
  incl. YouTube Shorts/TikTok/Facebook): DOCUMENTED no-add. Needs own
  developer apps + OAuth tokens in .env per platform, Instagram needs
  public media URLs, install is unpinned `pip install git+https://...`.
  Same platform wall as Postiz (TikTok unaudited SELF_ONLY, Meta dev
  mode + public https); no advantage over native scheduling.
- WorldInnovationsDepartment/sendcast (AGPL-3.0, 5 stars, one ~6MB Rust
  binary, 34 platforms, CLI/MCP, dry footprint claims): DOCUMENTED
  no-add. Lightest stack seen, but identical OAuth/dev-app/audit wall
  and token custody in a 5-star binary fails the trusted gate for
  identity accounts. Revisit only if a platform opens API scheduling
  without audit AND adoption/security evidence grows.
Verdict unchanged: native scheduling + slot_planner + schedule_gate.

Head-to-head, same planted queue + real system-gate accounts.json
(curious_en: youtube/facebook active; tiktok/pinterest blocked;
instagram/snapchat no entry):
- OLD v1.1.0: assigned all 4, exit 0 — en90 to youtube+facebook+tiktok+
  pinterest+instagram+snapchat at 12:00 (stealing the clean slot),
  en88 pushed to 20:00, en86-tiktok and en84-myspace assigned.
  Correct: 1/4, and that one in the wrong slot.
- NEW v1.2.0: en88-clean 12:00 platforms_verified=true; en90 rejected
  with 4 named platform reasons, en86 blocked-tiktok, en84 unknown
  platform; exit 1. Correct: 4/4.
- No-registry regression: clean queue still plans, marked
  accounts_registry=absent_platforms_unverified + platforms_verified=
  false (never silent trust; registry passed fresh, never embedded).
- 00:14 sample regression: en91 12:00 / en82 20:00, en80/ar94-paused/
  en84-defect/en95-self rejected — unchanged.

Applied: templates/publishing-scheduling/slot_planner.py v1.2.0
(accounts list input mirrors schedule_gate: entry + status active +
verified email, else reject with reason; platform dedupe).
Evidence: goals/goal/hidden_files/reels-tools-research/
2026-12-25-0444-scheduling/{queue.json,slot_planner_old.py}.
