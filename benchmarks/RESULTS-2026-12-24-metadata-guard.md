# Metadata guard — 2026-12-24 (scheduling/distribution axis, 18:44)

Gap in library first: schedule_gate.py (goal workspace) checks judge/hash/
account/slot but has NO title/description/hashtag field at all. An Arabic
title on the English account, 9 hashtags, an owner-name or contact leak in
the description all passed every gate.

Live search candidates, head-to-head vs registered postiz (UNDER_REVIEW,
AGPL, 44k stars, token audit pending) + native schedulers (current):
- Beacon (waiyanwh/beacon, AGPL-3.0, created 2026-12-10): one Rust binary +
  SQLite, YouTube/Facebook Pages/TikTok/Telegram, built-in MCP. Narrower
  than Postiz (no Instagram/Pinterest) but far lighter; 2 weeks old, holds
  account tokens, needs per-network developer apps/API approval. WAITLIST,
  no add (pending 65/66, no account test allowed).
- BrightBean Studio (AGPL, Django, 11 networks, no X), TryPost (AGPL, PHP,
  13 networks), Shoutrrr (Apache-2.0, Laravel/SQLite, 7 networks): all
  token-holding server stacks, none beats Postiz coverage or native
  schedulers on our platforms. REJECTED as duplicates with no measured
  superiority; revisit only if native scheduling breaks.
- No scheduler solves the text defect: all publish whatever title they are
  given. Adopted lesson = validate metadata ourselves, pre-scheduling.

Built templates/publishing-scheduling/metadata_guard.py (stdlib, MIT ours,
registry metadata-guard-check TESTED 80): identity-language script ratio,
platform title/description limits, hashtags 3-5 + no duplicates, banned/
identity terms, email/phone leak, duplicate title vs --titles file,
question-mark hook warning.
Simulation: 300 good ar/en cards across 5 platforms = 0 false positives;
13 planted defect types all caught (cross-language both ways, YT title
>100, hashtags 0/9/duplicate, banned term, owner name, email, phone,
empty title, unknown platform, duplicate title).
validate_library ok (259 capabilities, under_review 65/66), unittest 42 OK.
Limits: banned list is small/explicit (no context/dialect understanding);
platform limits change — recheck on any platform rejection. Next: run with
schedule_gate on the first real scheduling card; axis next = templates/skills/MCP.
