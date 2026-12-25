# Style Dictionary — rank #116 overall

- **ID:** `style-dictionary` · **Type:** Tool · **Status:** TESTED · **Score:** 68
- **Domains:** design-styles · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** تحويل design tokens لكل المنصات
- **Official source:** https://github.com/style-dictionary/style-dictionary
- **License:** Apache-2.0 · **Commercial rights:** Apache-2.0 commercial allowed, no per-render fees · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN - audit official source, isolated pinned install + checksum before any run (copy-paste wrong-tool command removed 2026-12-25)
- **Recommended for:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Avoid when:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط
- **Known limitations:** researched 2026-12-23, not yet simulation-tested; no score; transitive glob@10.5.0 deprecated with known vulns (npm warning 2026-12-24); local token build only, no network service
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Isolated npm style-dictionary@4.4.0 --ignore-scripts (Apache-2.0, 169 pkgs/56MB deleted): tokens.json (color+dimension) -> css/variables vars.css correct. Transitive glob@10.5.0 deprecation/vuln warning noted; local build only. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-24 · **Example:** npx style-dictionary build (config: source tokens.json, css/variables platform) -> vars.css

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
