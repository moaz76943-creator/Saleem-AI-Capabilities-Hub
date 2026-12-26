# Motion Director (agent skill) — rank #89 overall

- **ID:** `motion-director` · **Type:** Tool · **Status:** TESTED · **Score:** 75
- **Domains:** motion-graphics, ready-templates · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-26
- **What it solves:** مهارة وكيل: فيلم HTML كدالة نقية للزمن، صفر تبعيات، رندر حتمي + preflight safe-area + energy graph
- **Official source:** https://github.com/LEVYJOHAN/motion-director
- **License:** MIT · **Commercial rights:** MIT commercial allowed, no paid tier, no per-render fees · **Output rights:** yours
- **License layers:** code=MIT · weights=n/a · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN - system fonts in test, verify before shipping · service=n/a local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local only; Node>=22 + ffmpeg + Chromium-family; Remotion path excluded (license layer)
- **Platforms:** Linux, Windows, macOS · **Hardware:** Node 24 tested, ffmpeg 9.1, Playwright-cache Chromium headless shell
- **Install:** git clone --depth 1 (isolated); copy skills/motion-director; no npm install (zero deps)
- **Recommended for:** preflight safe-area audit لنصوص غير الكابشن قبل الرندر; رندر حتمي قابل لإعادة الإنتاج byte-identical لتكرار القوالب/HUD
- **Avoid when:** بديل عن مسار 3D animated-film أو محرك Muse 4 المقفل; بوابة energy كحكم سكون (استشاري فقط)
- **Known limitations:** flat HTML look - not 3D film quality, banned as full-Reel style; no caption blocks (givemotion wider); energy graph advisory: slow drift flagged as hold; young project (2026-12-13), no pinned release; render 16s/2s full-size: full Reel unmeasured
- **Alternatives:** primary=givemotion (preferred HTML-template track) · secondary=seek2mp4 (fastest render) · offline=ffmpeg/Manim
- **Fallback:** Keep givemotion/seek2mp4; motion-director complementary preflight/energy audit + deterministic iteration only. NOT in locked Muse-4 factory. · **Rollback:** Delete isolated clone; production unchanged.
- **Test results:** TESTED 2026-12-26 isolated own 2s 1080x1920 hook: stills+preflight 8.6s (safe-area warning caught headline y200), video 60f 16.0s bt709, re-render byte-identical sha256; energy graph overstates stillness (MAD 0.495 drift flagged hold) advisory only. Head-to-head seek2mp4 9.5s faster, givemotion 27.2-39.7s with caption blocks stays preferred. benchmarks/RESULTS-2026-12-26-motion-director.md · **Security:** MIT source read before run: scripts spawn only ffmpeg/ffprobe/which/Chromium; no fetch/telemetry/analytics; no account/API key · **Next review:** 2027-01-02
- **Last activity:** 2026-12-26 · **Example:** node scripts/doctor.mjs; node scripts/render.mjs stills film.html; node scripts/render.mjs video film.html --out out.mp4; node scripts/render.mjs energy out.mp4

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
