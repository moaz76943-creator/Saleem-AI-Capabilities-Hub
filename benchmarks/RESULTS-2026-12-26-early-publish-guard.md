# Scheduling 2026-12-26 12:44 — early-publish guard (publisher v1.4)

Live check: davidmosiah/youtube-shorts-agent (MIT, MCP+CLI, dry-run default,
containsSyntheticMedia) and preetamvr1595/youtube-autopilot (MIT skills)
documented no-add — token custody outside GitHub Actions single exit door,
overlap wider publisher gates (Gemini/slot/collision/ambiguous ledger).
Zenn GitHub-Actions Shorts scheduler confirms our pattern, narrower.
Official-change fact (multiple Dec-2026 quota guides citing Google docs):
since 2026-11-02 unaudited API projects are no longer private-locked and
videos.insert without privacyStatus defaults public; videos.insert own
bucket 100/day/project (our <=20/day fine).

Defect measured head-to-head (planted, slot 12:00 Asia/Amman):
- OLD youtube_body: run at slot-10/-9/-1min -> privacyStatus=public, no
  publishAt = publishes BEFORE the slot (due window opens 15min early;
  native threshold was >10min). Pre-Nov-2026 private lock masked this.
- NEW: any future slot -> private+publishAt; at/after slot -> public.
- OLD verify_youtube_response string-compared publishAt: equivalent
  RFC3339 "+00:00"/"+03:00" false-held AMBIGUOUS. NEW compares instants;
  wrong instant still AMBIGUOUS.
- Facebook same shape: OLD PUBLISHED inside last 10min. NEW facebook_state()
  checked before any network call: >10min SCHEDULED, <10min blocked-retry
  after slot (3h late window), at/after slot PUBLISHED.
Planted 7/7 timing + 3/3 format + FB 6/6 exact; dry-run exit 0, queue empty,
no live upload. Registry unchanged 308.
