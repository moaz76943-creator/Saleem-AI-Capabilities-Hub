# ArchiveBox (self-hosted web archiving) — rank #192 overall

- **ID:** `archivebox` · **Type:** Service · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** research, productivity, backup-recovery · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Self-hosted web archiving: save URLs as HTML/PDF/screenshot/WARC/media snapshots for evidence and offline reference.
- **Official source:** https://github.com/ArchiveBox/ArchiveBox
- **License:** MIT (verified 2026-12-23; 29,261 stars 2026-12-26) · **Commercial rights:** MIT code; archived content keeps its copyright - private evidence use · **Output rights:** Snapshots for private reference; do not republish archived content
- **License layers:** code=MIT (LICENSE verified 2026-12-23; 29,245 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; disk grows with snapshots
- **Platforms:** Linux (Python/Docker) · **Hardware:** moderate: Chromium + disk for snapshots
- **Install:** Docker/pip pinned; not installed - heavy, audit first
- **Recommended for:** evidence snapshots of sources/licenses/prices; offline research library
- **Avoid when:** archiving private/account pages; publishing snapshots of others content
- **Known limitations:** heavy dependency stack; disk usage; archiving logged-in pages risks leaking session data into snapshots
- **Alternatives:** primary=save page text/PDF manually (current) · secondary=trafilatura extraction (registered) · offline=itself (snapshots offline)
- **Fallback:** Manual text/PDF saves in workspace. · **Rollback:** Stop service; snapshots are plain files, delete archive dir.
- **Test results:** EXPERIMENTAL unscored 2026-12-26: live web audit only, no code executed (29,261 stars, MIT, pushed 2026-12-26, latest release v0.9.77 2026-10-27). Heavy browser-driven archiving stack unmeasured here; snapshots are also sent to archive.org by default (public archiving) so local-only mode must be proven before any private page; logged-in capture risks session data in snapshots. Manual save + trafilatura text stays primary. Retest pinned isolated on a local test page with public archiving off, verify formats + no external calls. Excellent tool, kept not removed for non-use. Evidence benchmarks/RESULTS-2026-12-26-critique-white-segment.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-26 · **Example:** archive a source page before citing it; snapshot competitor page

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
