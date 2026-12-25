# Mitsuba 3 — rank #273 overall

- **ID:** `mitsuba-3` · **Type:** Tool · **Status:** REJECTED · **Score:** 62
- **Domains:** animation, video · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** EPFL research path tracer, Python scene dicts, LLVM CPU variant; measured too slow/grainy for Reel motion.
- **Official source:** https://github.com/mitsuba-renderer/mitsuba3
- **License:** BSD-3-Clause (+ enhancements clause; GitHub NOASSERTION, LICENSE file read) · **Commercial rights:** BSD-3 commercial allowed, no paid tier · **Output rights:** yours
- **License layers:** code=BSD-3-Clause · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local render only; research renderer, no GUI/DCC pipeline
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU LLVM variant works (measured); 305MB venv; no GPU needed
- **Install:** pip install mitsuba==3.8.0 in isolated venv (deleted after test; reinstall to rollback)
- **Recommended for:** UNKNOWN
- **Avoid when:** Reel motion production on CPU-only VM; film-quality hero frames (Cycles)
- **Known limitations:** 6.4x slower than Three.js fast track at grainy spp32; dielectric water invisible vs sky, no procedural noise/bump/foam in scene dicts; 305MB venv; research API, no artist pipeline
- **Alternatives:** primary=Three.js SwiftShader (fast track) · secondary=Blender Cycles (quality primary) · offline=Three.js local
- **Fallback:** Use Three.js/Cycles routes; Mitsuba only if denoiser+procedural route proven on same frame. · **Rollback:** venv deleted 2026-12-25; pip install mitsuba==3.8.0 to restore.
- **Test results:** REJECTED measured 2026-12-25 orange-on-water 720x1280 60f spp32: 533.8s median 8.88s/f vs Three.js 83.4s (6.4x slower) vs Cycles ~29.5s/f richer scene; water invisible, orange washed, grain 32-64spp. Dr.Jit lazy timing trap: render-only 0.02-0.44s false, eval+write is true cost. benchmarks/RESULTS-2026-12-25-mitsuba-3d.md · **Security:** BSD-3 EPFL source, official PyPI wheel, isolated venv, local render, no account/telemetry; venv deleted · **Next review:** 2027-02-01
- **Last activity:** 2026-12-25 · **Example:** mi.set_variant('llvm_ad_rgb'); mi.render(mi.load_dict(scene)); dr.eval(img) before timing/write

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
