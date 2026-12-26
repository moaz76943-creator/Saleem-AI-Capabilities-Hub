# Scheduling/distribution — 2026-12-26 08:14 Asia/Amman

## Candidates (live search)
- JPalgo / padderzahoor / SJbuilds04 schedulers: verdicts stand (documented
  no-add 2026-12-26 03:44; random dealing / token custody / AI metadata vs
  topic-lock + GitHub Actions single exit + Gemini gate + dedup ledger).
- darckronoz issue (2026-12-22): same publishAt architecture; useful leads
  only — channel-level `uploadLimitExceeded` is separate from project quota
  (100 videos.insert/day own bucket since 2026-06-01), Shorts thumbnails.set
  since 2026-11-03. No adoption.

## Gap found + applied (official source)
YouTube Data API revision history 2026-11-16 (developers.google.com):
`paidProductPlacementDetails.hasPaidProductPlacement` no longer defaults to
false — omission = undeclared, not "none". Our publisher omitted it, and also
omitted `status.containsSyntheticMedia` although production Reels use
realistic AI-generated visuals + TTS (A/S disclosure field since 2024-10-30).

Fix in `reels-auto-publisher/publish_reels.py`: `youtube_body()` sends
`hasPaidProductPlacement:false` (meta override, real bool only) +
`containsSyntheticMedia:true` (meta override, real bool only),
`part=snippet,status,paidProductPlacementDetails`; `verify_youtube_response`
now also requires both declarations + selfDeclaredMadeForKids to round-trip,
else AmbiguousPublish (hold, never re-upload).

## Test (planted, head-to-head)
Old body: both declarations absent (0/2 declared). New: scheduled body exact
(private + publishAt 09:00Z + synthetic true + paid false), overrides work,
3 non-bool values rejected, verify catches 5/5 planted (dropped/flipped paid,
dropped/flipped synthetic, dropped publishAt), good response passes.
py_compile + publisher --dry-run exit 0. No live upload attempted.
Test: goals/goal/hidden_files/reels-tools-research/2026-12-26-0814-scheduling/test_yt_declarations.py
Registry unchanged. Next axis: templates/skills/MCP/bots.
