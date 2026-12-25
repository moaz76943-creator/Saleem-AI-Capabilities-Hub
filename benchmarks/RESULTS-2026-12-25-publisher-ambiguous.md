# RESULTS 2026-12-25 — publisher v1.2 ambiguous-failure duplicate guard (scheduling axis)

Live check (2026-12-25): YouTube `videos.insert` now has its own quota
bucket — 100 uploads/day per project, 1 unit/call (cut from ~1600 units
2025-12-04, own bucket 2026-06-01); thumbnails/update still 50 units from
the shared 10,000 pool. Our load (4 channels × 2 slots = 8/day on one
client) is far below the cap, so no quota guard is needed. Instagram
Content Publishing API still has NO schedule field and containers expire
in 24h — publish-at-slot design stands. New scheduler Queuezen (MIT,
FB/IG/YT, no TikTok/Pinterest, Node app, token custody, evergreen
recycling) documented no-add: same OAuth/audit wall as Postiz, narrower
than our official-API publisher, no «الصور» gate. Beacon/Postory/Posthive/
Couper/Sendcast already documented/rejected in earlier cycles.

Defect in publisher v1.1 (unmeasured until now): a final publish call
failing ambiguously — timeout/connection/5xx after the server processed
it (FB finish, IG media_publish, YT resumable PUT, Pinterest pin POST,
TikTok unconfirmed publish_id) — was recorded as plain "error", so the
next run retried the whole flow and could create a duplicate public post.
Same for a crash mid-call (no intent row existed). Permanent 4xx and
transient errors also retried forever, burning IG containers/quota.

v1.2 fix (`~/workspace/reels-auto-publisher/publish_reels.py`): fsynced
"intent" row before each platform call; `final_request` wraps the one
post-creating call per platform and classifies failure — timeout/
connection/5xx → ambiguous (auto-retry blocked until human reconciles and
appends a "cleared" row), 429 → transient, other 4xx → dead-letter at
once; transient errors dead-letter after 5 attempts; dangling intent
(crash) = ambiguous; unexpected response shape (KeyError/ValueError/
TypeError) = ambiguous; IG container ERROR now fails fast as permanent.
Other platforms of the same Reel proceed; item stays queued until all ok.

Head-to-head, same 11 planted ledger scenarios
(`hidden_files/reels-tools-research/2026-12-25-1344-scheduling/test_publisher_v12.py`):
v1.1 retry logic wrong 4/11 (retried ambiguous, dangling-intent, dead,
exhausted); v1.2 wrong 0/11; final-call classification 6/6
(timeout/connection/503 ambiguous, 403/400 permanent, 429 transient,
200 pass). Regression: v1.1 gate test ALL PASS, dry-run clean,
py_compile OK. No live posting attempted (no tokens filled; GOLDEN_V1
not yet >80). Registry unchanged at 299, validate OK (publisher is
project code, not a library candidate).
