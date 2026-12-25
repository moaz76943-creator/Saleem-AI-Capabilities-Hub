# vork (Voyager) — rank #291 overall

- **ID:** `vork` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** animation, video · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** Headless 3D/VFX render engine for AI agents, JSON scenes, Rust/Slang Vulkan/Metal.
- **Official source:** https://voyager.so/blog/what-is-vork
- **License:** vork Preview License (source-available, not open source) · **Commercial rights:** free incl. commercial during research preview only; later versions may be paid · **Output rights:** yours per preview license
- **License layers:** code=proprietary service · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=proprietary paid
- **Cost:** FREE_LIMITED · **Limits:** preview only
- **Platforms:** macOS, Linux, Windows · **Hardware:** Apple Silicon or NVIDIA/AMD GPU with Vulkan ray queries; CPU-only unsupported, paid cloud otherwise
- **Install:** DO NOT INSTALL on CPU-only VM; documented rejection 2026-12-25
- **Recommended for:** UNKNOWN
- **Avoid when:** CPU-only free pipeline
- **Known limitations:** no CPU rendering route on this VM; license terms for later versions unset; research preview, fog/volumes ignored
- **Alternatives:** primary=Three.js SwiftShader (fast track) / Blender Cycles (quality) · secondary=Godot Movie Maker · offline=Three.js local
- **Fallback:** Use Three.js/Cycles routes. · **Rollback:** Nothing installed.
- **Test results:** REJECTED 2026-12-25 documented (no install): needs GPU ray queries or paid cloud ($19/mo workspace + GPU/second); preview license may become paid. Fails truly-free + CPU-only gates. benchmarks/RESULTS-2026-12-25-threejs-cpp-3d.md · **Security:** source-available preview; not installed · **Next review:** 2027-01-15
- **Last activity:** 2026-12-24 · **Example:** none - rejected at gates

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
