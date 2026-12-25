# Revideo — rank #226 overall

- **ID:** `revideo` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** motion-graphics · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** محرك موشن TS بديل Motion Canvas
- **Official source:** https://github.com/midrender/revideo
- **License:** MIT · **Commercial rights:** MIT commercial allowed, no per-render fees · **Output rights:** yours
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** npm install @revideo/core@0.11.0 @revideo/2d@0.11.0 @revideo/renderer@0.11.0 (isolated, pin)
- **Recommended for:** UNKNOWN
- **Avoid when:** any production use until render crash fixed upstream and retested head-to-head
- **Known limitations:** render crash measured 2026-12-24, no output; 3 undeclared package deps; repo stale since 2026-07-15, team moved to Midrender; 387MB + 413MB Chrome; telemetry opt-out required
- **Alternatives:** primary=vawe (@vawe/cli) · secondary=ffmpeg/Manim · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** TESTED 2026-12-24 isolated, same 2s 1080x1920 Arabic hook sample as vawe: install 387MB node_modules + 413MB puppeteer Chrome; renderer package missing 3 undeclared deps (@revideo/vite-plugin, @revideo/telemetry, @revideo/ui) added manually; render crashed after 33s 'The thread is not available in the current context', no output. Head-to-head vs vawe 2.0.1 (62MB, rendered 2s draft, Arabic RTL correct): Revideo REJECTED. Benchmarks/RESULTS-2026-12-24-vawe-revideo.md · **Security:** MIT source; PostHog telemetry counts renders unless DISABLE_TELEMETRY=1 (set in test) · **Next review:** 2027-01-24
- **Last activity:** 2026-12-24 · **Example:** renderVideo() headless (FAILED in our test, see test_results)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
