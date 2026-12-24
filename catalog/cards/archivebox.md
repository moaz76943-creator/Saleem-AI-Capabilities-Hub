# ArchiveBox (self-hosted web archiving) — rank #163 overall

- **ID:** `archivebox` · **Type:** Service · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** research, productivity, backup-recovery · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Self-hosted web archiving: save URLs as HTML/PDF/screenshot/WARC/media snapshots for evidence and offline reference.
- **Official source:** https://github.com/ArchiveBox/ArchiveBox
- **License:** MIT (LICENSE verified 2026-12-23; 29,245 stars; updated 2026-12-22) · **Commercial rights:** MIT code; archived content keeps its copyright - private evidence use · **Output rights:** Snapshots for private reference; do not republish archived content
- **License layers:** code=MIT (LICENSE verified 2026-12-23; 29,245 stars; updated 2026-12-22) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** self-hosted, no quotas; disk grows with snapshots
- **Platforms:** Linux (Python/Docker) · **Hardware:** moderate: Chromium + disk for snapshots
- **Install:** Docker/pip pinned; not installed - heavy, audit first
- **Recommended for:** evidence snapshots of sources/licenses/prices; offline research library
- **Avoid when:** archiving private/account pages; publishing snapshots of others content
- **Known limitations:** heavy dependency stack; disk usage; archiving logged-in pages risks leaking session data into snapshots
- **Alternatives:** primary=save page text/PDF manually (current) · secondary=trafilatura extraction (registered) · offline=itself (snapshots offline)
- **Fallback:** Manual text/PDF saves in workspace. · **Rollback:** Stop service; snapshots are plain files, delete archive dir.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** archive a source page before citing it; snapshot competitor page

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
