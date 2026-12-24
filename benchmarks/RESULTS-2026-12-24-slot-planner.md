# Slot planner + scheduler platform audit — 2026-12-24 (scheduling/distribution axis, 19:14)

Library first: postiz UNDER_REVIEW (AGPL, token audit pending), mixpost
DEPRECATED (free Lite lacks IG/TikTok/YT/Pinterest), metadata_guard +
schedule_gate built. Gap: nothing assigns the QUEUE — highest «الصور»
score first into 12:00/20:00 Asia/Amman, per identity, vs the ledger.

Live platform audit (decisive, changes Postiz verdict):
- TikTok CLOSED for self-hosted/internal: own developer app unaudited =
  SELF_ONLY, private accounts only, 5 users/24h; Content Sharing
  Guidelines: "A utility tool to help upload contents to the account(s)
  you or your team manages" is NOT acceptable for audit. Postiz, Mixpost
  and any own app hit the same wall. Native TikTok Studio scheduling
  remains the only public route.
- YouTube OPEN: unaudited-project private lock lifted 2026-11-02;
  videos.insert has own 100/day bucket since 2026-06; audit only for
  extra quota. API scheduling (publishAt) viable for own channel.
- Facebook OPEN for own Pages: Development Mode / Standard Access posts
  to Pages of app-role holders without App Review; Advanced Access +
  Business Verification only for other people's Pages. Reels API
  scheduled via published=false + scheduled_publish_time (10min-75d).
- Mixpost Lite 3.0.1 (2026-12-18) now AGPL-3.0 (2.x was MIT); free tier
  Facebook/X/Mastodon/Bluesky/Pixelfed only, IG/TikTok/YT/Pinterest in
  Pro $299 one-time. Fails free rule for our platforms. Stays DEPRECATED.
- Postiz: narrowed, stays UNDER_REVIEW — heavy stack (Next/Nest/Postgres)
  + token custody buys nothing on TikTok (closed) and nothing needed on
  YT/FB (thin own-API or native suffices at 2 slots/day/identity).

Built templates/publishing-scheduling/slot_planner.py (ours, MIT, stdlib):
highest-first, separate haltaalam_ar/curious_en queues, ledger-occupied
and cancellation-pending slots blocked per platform, 60m lead skip,
rejects <85 / defects / non-«الصور» judge / cross-language / same reel
under two identities / already-scheduled. Exit 1 if any rejected.

Unified planted sample (now 2026-12-24 19:14 Amman) vs manual FIFO:
- FIFO: 86 before 94, 70-with-defects + cross-language + self-judged 95
  unfiltered, instagram reel onto cancellation-pending Fri 12:00.
- Planner: 94 -> Fri 12:00, 86 -> Fri 20:00, en91 -> Fri 12:00 (own
  queue), 4/4 planted defects rejected with reasons, today 20:00
  skipped inside lead, instagram reel pushed to Fri 20:00. Clean queue
  exit 0. ALL PASS.
Registered slot-planner-check TESTED 80. Rule: plan queue with
slot_planner -> schedule_gate per card -> native scheduling -> proof in
ledger. Assignment is a plan, never a scheduled state.
