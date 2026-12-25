# Scheduling axis — slot_planner English-only/>80 fix + new schedulers audit — 2026-12-25 00:14

Library first: postiz UNDER_REVIEW, mixpost DEPRECATED, metadata_guard +
slot_planner TESTED 80, schedule_gate already >80. Gap found by reading:
slot_planner still enforced the superseded <85 floor and still assigned
the Arabic queue after Saleem's English-only order (2026-12-24 23:00/23:02).
A planner disagreeing with schedule_gate is a defect factory: eligible
81-84 Reels starve, paused Arabic Reels get slots.

Live search (GitHub + YouTube metadata ppIpi33e94Y, FB1qeGAR9MA,
a71ep45k6kc, 6ifqoQmQ_GA, gOYuaMz3LPo, fSkoyDwrG3c; no captions needed,
claims verified at repos):
- couperai/couper-poster (MIT, created 2026-12-18, 0 stars, 9 commits,
  Node+SQLite ~100-150MB, IG/FB/YT/Pinterest/Threads, MCP, dry-run):
  REJECTED for identity use — fails trusted/widely-used gate for a tool
  holding non-expiring Page tokens in .env + sudo install + public
  /media URLs; no TikTok; Pro upsell. Revisit only with adoption +
  security audit; never with identity accounts on current evidence.
- postory-io/postory (AGPL, created 2026-12-19): REJECTED — weekly
  install telemetry + hourly cloud check, OpenRouter-key centric.
- adeel1608 Postline (MIT): no live publication verified by its own
  README; heavy Supabase/Cloudflare stack. Not above native.
- AstaBlackClove/posthive (AGPL, Next/Fastify/Postgres/Redis, Pro API):
  heavier than Postiz, no advantage. openpublish archived 2026-09-14.
- Verdict unchanged: native scheduling + slot_planner + schedule_gate
  stays primary; no new scheduler registered (pending cap respected).

Applied fix templates/publishing-scheduling/slot_planner.py v1.1.0:
score >80 (bool excluded), haltaalam_ar paused by default with explicit
auditable paused_identities override for reopening on Saleem's order.
Head-to-head, same 6 planted (now 2026-12-25 00:14 Amman):
- Old: ar94 ASSIGNED 12:00 (paused identity!), en82 rejected "<85",
  en91 assigned; en80/en84-defect/en95-self rejected. 2/6 wrong.
- New: en91 -> 12:00, en82 -> 20:00; en80 "not > 80", ar94 paused,
  en84 defect, en95 self-judge rejected with reasons. 6/6.
- Clean en82 queue exit 0; explicit reopen override ar94 exit 0.
Registry slot-planner-check updated (TESTED 80 kept, no score inflation).
