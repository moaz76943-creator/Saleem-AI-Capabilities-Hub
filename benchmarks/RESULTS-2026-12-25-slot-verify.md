# Slot gate + response verification — 2026-12-25 18:44 cycle (scheduling/distribution)

Live search head-to-head vs our official-API publisher (gate v1.2,
intent/ambiguous ledger). New leads documented, not added
(cap 52/52, resolve-before-add):
- creator-publish 0.1.0 (MIT, PyPI): official-API adapters with
  dry_run + SQLite/APScheduler queue. Same OAuth/app-review wall,
  token custody in env, no «الصور» gate/ledger. Documented no-add.
- mohammedazzouzi1/cross-platform-publishing-engine (2026-12-10):
  idempotent dry-run-first queue, DST-gap scheduling, verifies
  returned YouTube publishAt/privacyStatus, manual_review on
  ambiguous mutation. Overlaps our v1.2; verification lesson adopted.
- azeemkafridi/bulkpublish-api (MIT SDK): hosted service custody of
  accounts/tokens. Rejected (custody), same as couper/postory/Queuezen.
- Instagram Graph API re-confirmed live: no scheduled_publish_time
  (Facebook Page only), containers expire 24h — our publish-now-at-
  slot design stands.

## Applied independently: publisher v1.3 gates
Gaps found in publish_reels.py, planted head-to-head 11 cases
(old 2/11 -> new 11/11):
1. Slot gate: validate_meta never checked the slot itself — a meta
   at 03:00 or 12:37 Asia/Amman, or 20:00 UTC (=23:00 Amman), would
   publish off-slot. Now scheduled_at must be exactly 12:00:00 or
   20:00:00 Asia/Amman (any offset spelling of that instant passes).
2. YouTube response verification: returned privacyStatus/publishAt
   now checked against the request; publishAt silently dropped
   (video private forever) or public-early or shifted raises
   AmbiguousPublish — ledger holds for reconcile, never re-uploads.
   Ledger row now records state scheduled/published like Facebook.
3. Facebook finish response must confirm success=true, else
   ambiguous hold. Instagram container EXPIRED = permanent (was
   5-minute poll timeout misclassified as transient).
Dry-run exit 0, queue empty. Registry unchanged (303, cap 52/52).
Test: goals/goal/hidden_files/reels-tools-research/
2026-12-25-1844-scheduling/test_slot_verify.py
