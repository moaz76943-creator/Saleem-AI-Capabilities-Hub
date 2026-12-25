# RESULTS 2026-12-25 — reels-auto-publisher gate v1.1 (scheduling axis)

Live check (2026-12-25): Facebook Reels API native-schedules
(`video_state=SCHEDULED`, `scheduled_publish_time` 10 min..29 days);
Instagram Content Publishing API has NO scheduling; TikTok direct post from
an unaudited client is SELF_ONLY + private-account only (public attempt =
403 `unaudited_client_can_only_post_to_private_accounts`), audit rejects
internal-utility apps. YouTube `publishAt` requires private status.

Defects in publisher v1.0 (head-to-head, 12 planted cases, same metadata):
old gate wrongly passed 8 — self-declared score (any evaluator), judged
file swapped after scoring, empty platforms (moved to published/ with zero
posts), unknown platform (KeyError mid-loop after partial posting),
timezone-naive scheduled_at, stale slot 5h late, future slot published
immediately on all platforms, empty title — and crashed on string score.
It also sent TikTok `PUBLIC_TO_EVERYONE` unaudited (guaranteed 403),
recorded TikTok ok on publish_id without status proof, let Pinterest pin
unprocessed media after poll timeout, keyed the ledger without identity
(second identity blocked for same file), and picked queue items
alphabetically instead of by slot.

v1.1 fix (`~/workspace/reels-auto-publisher/publish_reels.py`): fail-closed
`validate_meta` (evaluator «الصور» only, numeric score >80, zero_sev0,
judged_sha256 == file sha256, tz-aware scheduled_at, due window 15m
early..3h late, non-empty known platforms); Facebook SCHEDULED + YouTube
publishAt native-schedule up to 29d ahead, IG/Pinterest/TikTok wait for
slot; TikTok blocked until TIKTOK_AUDITED=1 post-audit + status-fetch proof
(PUBLISH_COMPLETE); Pinterest poll timeout raises; ledger keyed
identity+sha256+platform; queue sorted by slot, one NEW Reel per identity
per run, retries of started items always allowed.

Test: 12/12 PASS (`hidden_files/reels-tools-research/2026-12-25-0914-scheduling/test_publisher_gate.py`),
dry-run on empty queue clean, py_compile OK. No live posting attempted
(no tokens filled yet; nothing scheduled — GOLDEN_V1 not yet >80).
Registry unchanged (publisher is project code, not a library candidate).
