# sharp — rank #5 overall

- **ID:** `sharp` · **Type:** Programming Library · **Status:** TESTED · **Score:** 86
- **Domains:** images, design, reels · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** Fast image resize/composite/format conversion (libvips) for thumbnails, Reel covers, dataset images.
- **Official source:** https://sharp.pixelplumbing.com
- **License:** Apache-2.0 (package.json verified) · **Commercial rights:** allowed (Apache-2.0) · **Output rights:** yours
- **License layers:** code=Apache-2.0 (package.json verified) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS · **Hardware:** UNKNOWN - assume CPU-only until verified
- **Install:** npm install sharp (pin version)
- **Recommended for:** Reel covers; thumbnails; dataset image normalization
- **Avoid when:** vector editing; AI image generation
- **Known limitations:** native binaries; pin version and verify platform build
- **Alternatives:** primary=ffmpeg · secondary=ImageMagick (verify license) · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** Isolated npm install + generated 1080x1920 PNG (33KB) 2026-12-22. Native binaries via npm - pin version. · **Security:** SECURITY_REVIEWED (own code, read-only analyzer) · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** node -e "require('sharp')('in.png').resize(1080,1920).toFile('out.png')" (مجرّب معزول 2026-12-22)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
