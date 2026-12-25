# Maker gate format floor — 2026-12-25 18:26 cycle (viral-reels-makers)

Capability served: 2 (hook understood instantly — a 4:5/low-res/choppy
master wastes it) + 5 (measured repair before scheduling).

## Gap measured before fix
`maker_gate.verdict` only checked width<height ("vertical"). Planted
production dicts, same clean base (1080x1920@30, hook 22, -14 LUFS):
- 720x900 (4:5): PASS
- 360x640 (low-res): PASS
- 1080x1920@12fps: PASS
- clean 1080x1920@30 and 720x1280@24: PASS (controls)
deliver_guard checks container/codec/VFR/bitrate but not dimensions;
video_guard checks 9:16 only for generated clips, not maker output.

## Fix
templates/viral-reels-makers/maker_gate.py: aspect within 0.02 of 9:16
always (proxy included — wrong-shape proxy proves nothing); production
also width>=720 and fps>=24 when fps is reported (1080x1920@30 target,
720p usable floor). Proxy waives resolution/fps only.

## After, same sample
720x900 REJECT (aspect), 360x640 REJECT (width), 12fps REJECT (fps);
clean, 720x1280@24 and proxy 540x960 still PASS. 3/3 planted caught,
0 false. Locked in tests/test_skills.py MakerGate.
Limit: dict-level planted sample, not a real maker render; fps absent
from critique dict is not rejected (critique always reports fps).

## Pending resolved before any addition
comfyui UNDER_REVIEW -> EXPERIMENTAL unscored. Connector source audit,
no code executed: README @74f3d6c, LICENSE GPL-3.0 @f288702, HEAD
9d14e33 pushed 2026-12-25. Official README: GPU-saturating local
engine, biggest models on as low as 4GB VRAM + 8GB RAM; partner nodes
are closed/paid models (excluded), cloud excluded, custom nodes are
code execution. No GPU here, CPU path unmeasured. WIP cap 52 -> 51.
Reconsider only: isolated CPU run, named commercially-licensed
weights pinned+checksummed, each custom node audited.

## Live search
github_stars viral-reels-makers top15: MoneyPrinterTurbo/HyperFrames/
OpenMontage/rea-video/video-shotcraft registered; hypit/LivePortrait/
Duix NOASSERTION cloning; Pixelle/OpenMotion documented no-add.
New lead latent-spaces/brag (MIT, 24,855 stars) audited README
@7b6f80a: launch-video skill on HyperFrames (TESTED 70) with music/
soundtrack included (music banned) + hosted letsbrag.app funnel ->
documented no-add in registry/discovery_seen.json. Toonflow/OpenCreator
not added (cap, no proven gap vs registered stack). daily_top_tools:
nothing exceptional.
