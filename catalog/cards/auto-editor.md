# auto-editor (automatic silence/loudness cutting) — rank #29 overall

- **ID:** `auto-editor` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** reels, video, animation, editing, hooks · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Nim CLI that cuts silent/static parts automatically and can export timelines. 6,566 stars 2026-12-23. Directly relevant to cutting silence >0.22s in Reels.
- **Official source:** https://github.com/WyattBlue/auto-editor
- **License:** Unlicense / public domain (LICENSE verified 2026-12-23) · **Commercial rights:** allowed (public domain) · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=Unlicense / public domain (LICENSE verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** single binary + ffmpeg; CPU-only; unmeasured
- **Install:** UNKNOWN - pinned release binary with checksum, isolated; never curl-pipe-shell
- **Recommended for:** silence removal pre-pass for Reels voiceover
- **Avoid when:** blind auto-cut without listening to joins
- **Known limitations:** aggressive cuts can clip sentence starts/ends - margin tuning mandatory; threshold depends on recording noise floor
- **Alternatives:** primary=ffmpeg silenceremove (registered ffmpeg) · secondary=manual edit · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: pinned binary on synthetic voice+silence clip vs ffmpeg silenceremove, measure cut accuracy and Arabic sentence integrity. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** auto-cut long silences from voiceover before caption sync, keeping margin

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
