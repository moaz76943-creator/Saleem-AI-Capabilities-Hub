# Godot (Movie Maker) — rank #109 overall

- **ID:** `godot` · **Type:** Tool · **Status:** TESTED · **Score:** 72
- **Domains:** animation, video, reels · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** MIT 3D engine; Movie Maker offline frame recording from GDScript scenes, Compatibility OpenGL renderer runs on CPU llvmpipe.
- **Official source:** https://godotengine.org
- **License:** MIT · **Commercial rights:** MIT commercial allowed, no paid tier, no per-render fees · **Output rights:** yours
- **License layers:** code=MIT · weights=n/a · data=n/a - own procedural scenes · audio=n/a · fonts=verify per font before shipping · service=n/a local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local render only; Movie Maker needs display/Xvfb (headless=dummy renderer, records nothing)
- **Platforms:** Linux, Windows, macOS · **Hardware:** 155MB binary; OpenGL Compatibility renderer on Mesa llvmpipe CPU software GL works (measured)
- **Install:** official linux x86_64 zip extracted to ~/workspace/tools/godot (already present)
- **Recommended for:** معاينة حركة 3D سريعة ومشاهد أشكال بسيطة/فيزياء قبل رندر Cycles; تكرار سريع على التكوين والكاميرا بلا GPU
- **Avoid when:** بديل جودة فيلم عن Cycles حتى بوابة ماء بشيدر + تكوين ممتلئ وحكم مقارن; رندر --headless بلا Xvfb (يسجل لا شيء)
- **Known limitations:** flat/stylized look without custom shaders; below animated-film bar as-is; Movie Maker needs Xvfb/display; --headless records nothing; llvmpipe ~1.2s/frame wall at 720x1280 under load; 1080x1920 untested; Arabic captions/voice pipeline not integrated (frames only)
- **Alternatives:** primary=Blender Cycles (quality primary) · secondary=Three.js headless Chrome · offline=Blender Cycles
- **Fallback:** Keep Cycles primary for hero scenes; Godot candidate fast-motion/preview track only. · **Rollback:** Remove ~/workspace/tools/godot; production pipeline unchanged.
- **Test results:** TESTED 2026-12-24 isolated, orange-on-water 2s 720x1280 60f: 71-77s wall (~1.2s/frame, llvmpipe 427-469ms/frame) vs Blender Cycles 29.5s/frame and EEVEE-software >391s unfinished (killed). Motion verified (fill 5.7->7.0%, MAD 3.62). Visual: flat water/background, game look, below film bar. benchmarks/RESULTS-2026-12-24-godot-eevee-3d.md | DEMOTED secondary 2026-12-25: Three.js SwiftShader similar speed, far fuller frame (benchmarks/RESULTS-2026-12-25-threejs-cpp-3d.md) · **Security:** MIT source (godotengine/godot); local binary run only, no account/telemetry observed · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** xvfb-run -a Godot --path proj --resolution 720x1280 --write-movie frames/f.png --fixed-fps 30 --quit-after 60

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
