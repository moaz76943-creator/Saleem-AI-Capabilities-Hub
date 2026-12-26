# Mosio — rank #90 overall

- **ID:** `mosio` · **Type:** Tool · **Status:** TESTED · **Score:** 75
- **Domains:** motion-graphics, ready-templates · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** محرك مشاهد HTML إلى MP4 حتمي للوكلاء، كاش لكل مشهد يعيد رندر المتغير فقط، CLI/MCP/مهارات
- **Official source:** https://github.com/usemosio/mosio
- **License:** MIT OR Apache-2.0 · **Commercial rights:** MIT OR Apache-2.0 commercial allowed, local engine no account/credits; Mosio Cloud paid/credits excluded · **Output rights:** yours
- **License layers:** code=MIT OR Apache-2.0 · weights=n/a · data=UNKNOWN · audio=UNKNOWN - cloud voice/sound excluded · fonts=Inter + Noto Color Emoji SIL OFL 1.1 in setup (stated by setup output) · service=local only; cloud excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI only; MOSIO_TELEMETRY=off + DO_NOT_TRACK=1 mandatory (Sentry on by default in release binaries); TMPDIR on roomy disk; cloud/voice/music/posting features excluded
- **Platforms:** Linux, Windows, macOS · **Hardware:** Node >=22.12 for npm path; setup downloads pinned Chromium+ffmpeg+fonts+libraries 213.7MB, ~535MB total footprint; peak RSS 847MB measured at 1080x1920
- **Install:** npm install @usemosio/cli@0.1.5 (isolated, --ignore-scripts), then mosio setup into isolated MOSIO_HOME
- **Recommended for:** إعادة رندر مشهد واحد متغير في قوالب HTML/HUD متعددة المشاهد بدل الكل; فحص plan/inspect/check JSON قبل الرندر
- **Avoid when:** داخل مصنع GOLDEN المقفل قبل تجاوز GOLDEN_V1; رندر كامل من الصفر (seek2mp4 أسرع) أو تأليف بلوكات/كابشن (givemotion); أي استخدام سحابي/صوت/موسيقى/نشر من Mosio Cloud
- **Known limitations:** preview 0.1.0-next, repo 4 days old, 16 stars at test; ~535MB footprint vs givemotion 2.7MB; setup download 213.7MB/115s; telemetry on by default unless MOSIO_TELEMETRY=off/DO_NOT_TRACK=1; default capture lossy jpeg:95; png lossless mode untested; flat HTML look - not 3D film quality; audio/captions untested; not in locked GOLDEN factory (five tools only until GOLDEN_V1 passes)
- **Alternatives:** primary=givemotion · secondary=seek2mp4 · offline=ffmpeg/Manim
- **Fallback:** givemotion stays preferred HTML-template authoring, seek2mp4 fastest full render; Mosio only for multi-scene iteration where per-scene cache pays. · **Rollback:** Remove isolated install + MOSIO_HOME toolchain; production pipeline unchanged (done after test).
- **Test results:** TESTED 2026-12-25 isolated: 2-scene 2s English hook 1080x1920 30fps full render 20.8s; edit 1 scene re-render 7.2s (30/60 frames, plan hit/miss exact); unchanged re-render 0.38s 0 frames byte-identical sha256; frames visually verified; E_TMP_SPACE fail-closed. Audio/captions/transitions/full-Reel untested. benchmarks/RESULTS-2026-12-25-mosio-templates.md · **Security:** MIT OR Apache-2.0 source; npm tarball 9 files no install scripts/deps, platform pkg 70MB; Sentry telemetry ON by default in release binaries (opt-out env verified in docs, set in test); init writes third-party AGENTS.md/CLAUDE.md (untrusted, not followed) · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** MOSIO_TELEMETRY=off DO_NOT_TRACK=1 mosio init ./v --width 1080 --height 1920; mosio check/plan/inspect ./v; mosio render ./v -o out.mp4

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
