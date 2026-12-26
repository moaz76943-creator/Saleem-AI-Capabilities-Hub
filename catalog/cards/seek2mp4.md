# seek2mp4 — rank #101 overall

- **ID:** `seek2mp4` · **Type:** Tool · **Status:** TESTED · **Score:** 74
- **Domains:** motion-graphics, ready-templates · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** محرك HTML إلى MP4 حتمي عبر window.seek(t)، Apache-2.0، motion blur، أسرع رندر من givemotion لكنه رندرر فقط
- **Official source:** https://github.com/TongDucThanhNam/seek2mp4
- **License:** Apache-2.0 · **Commercial rights:** Apache-2.0 commercial allowed, no paid tier, no per-render fees · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=n/a · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN - system fonts in test, verify before shipping · service=n/a local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local render only; Electron runtime download ~160MB on setup; Linux CPU/SwiftShader backend (no GPU path)
- **Platforms:** Linux, Windows, macOS · **Hardware:** Node >=22.12 (24 tested), ffmpeg, Electron 45 bundled via setup
- **Install:** npm install seek2mp4@0.2.10 (isolated, pin) + npx seek2mp4 setup
- **Recommended for:** رندر سريع لصفحات seek(t) الحتمية ومشاهد three.js/WebGL; motion blur حقيقي عبر subframes
- **Avoid when:** بديل عن givemotion للقوالب/الكابشن; بديل عن مسار 3D animated-film
- **Known limitations:** renderer only: no captions/blocks/check/review; manual window.seek(t) authoring per element; 293MB install incl Electron vs givemotion 2.7MB; young project 0.2.10, Linux CPU backend several x slower than its Windows GPU path; audio mux untested
- **Alternatives:** primary=givemotion · secondary=ffmpeg/Manim · offline=ffmpeg/Manim
- **Fallback:** givemotion stays preferred HTML-template track; seek2mp4 complementary fast backend for seek-driven/three.js pages. · **Rollback:** Remove isolated install + ~/.local/state/seek2mp4; pipeline unchanged.
- **Test results:** TESTED 2026-12-25 isolated head-to-head same 2s hook 1080x1920: 9.5s render (givemotion rerun 27.2s), motion-blur subframes4 18.9s, frames 5/30/59 visually equivalent. Install 293MB vs givemotion 2.7MB. benchmarks/RESULTS-2026-12-25-seek2mp4.md · **Security:** Apache-2.0 source (TongDucThanhNam/seek2mp4); Electron dep; no account; setup state file disclosed · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** npx seek2mp4 render page.html -o out.mp4 --width 1080 --height 1920 --fps 30 --duration 2 [--subframes 4]

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
