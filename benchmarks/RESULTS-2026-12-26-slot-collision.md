# Scheduling/distribution — 2026-12-26 03:44 Asia/Amman

## Candidates (live search)
- **JPalgo/youtube-shorts-scheduler** (MIT, created 2026-12-14): PySide6 desktop app,
  splits a folder randomly/evenly across own channels, publishAt via official API,
  resumable uploads, dry-run FakeUploader, pytest/CI. **Documented no-add**: random
  dealing conflicts with topic-lock + exactly-one-target_channel + fill-primary-first
  (CH10/CH8/CH4/CH3); desktop GUI + local token custody vs GitHub Actions single exit
  door; no Gemini gate, no published_log dedup, no ambiguous-failure ledger. Ours wider.
- **SJbuilds04/yt-auto-uploader**: self-hosted dashboard, Drive ingest, AI titles —
  token custody + AI metadata, documented no-add.
- **padderzahoor/youtube-shorts-scheduler**: single-channel CSV batch, documented no-add.
- Zenn GitHub-Actions publishAt write-up: same architecture we already run; confirms
  unaudited API project = private-locked uploads (our CH1 test upload was public, so
  project evidently not locked), quota shared per Cloud project.

## Gap found + applied independently
Per-item gate could not see the whole queue: two different Reels on the SAME channel
at the same 12:00/20:00 slot both passed validation (double-booking, cannibalisation,
breaks fill-primary-first). Added `slot_collisions()` pre-scan in
`reels-auto-publisher/publish_reels.py`: same channel + same instant (tz-normalised)
= both held with reslot error; same slot on different channels is the intended design
and never collides.

## Test (planted, head-to-head old vs new)
Old: 0/3 collision shapes caught (no queue-level check existed).
New: 6/6 exact — same-channel same-slot caught, diff-channel same-slot PASS,
12 vs 20 PASS, same instant in +03:00 vs Z notation caught, naive time left to
validate_meta, three-way collision caught as one group.
Real queue dry-run: exit 0, no collisions, no regressions.

Registry unchanged (306). Next axis: templates/skills/MCP/bots.
