# Clean SFX seeded takes + swipe/thud — 2026-12-24 23:14 cycle (sfx-clean)

Live search (GitHub/web) head-to-head vs registered stack (our make_sfx +
sfx_guard TESTED 80, Kenney UI CC0 TESTED_NARROW 76, Sonniss 74, jsfxr 66,
earshot/sfx-kit UNDER_REVIEW; pending cap 61/61 full, so no new
UNDER_REVIEW without resolving one first):
- uppercut-sound-effect-synth 1.0.0 (PyPI, MIT, 13.2kB wheel, numpy-only,
  13 deterministic seeded sounds whoosh/pop/click/ding + sha256 manifest):
  closest class to ours and wider (13 vs 4). NOT adopted/tested: the
  downloaded wheel failed the runtime execution-risk check, so it was
  deleted uninstalled/unrun. Waitlist candidate; no score invented.
- rudqlsdla/foleykit (MIT code / CC0 sounds, 1000 code sounds, trailer
  pack only 10 whoosh/hit/riser): wider catalogue but 5 stars, git-install,
  rendered -16 LUFS / -1 dBTP (too hot under voice without re-normalize),
  most packs (nature/mecha/game/weapons) off-domain or red-line filtered.
  Documented no-add (cap full); revisit only if trailer pack beats ours
  in a guard-checked sample.
- m4bwav/sfxwright (MIT skill+script, provenance per file, sync-point
  placement): same guard/provenance class as sfx_guard+sfx.json; game/
  ComfyUI focus. REJECTED as duplicate-class; its two lessons adopted
  below (seeded variation sets, per-file provenance hash).
- RezaParsian/free-sfx-bgm-pack: license NOASSERTION + BGM music tracks.
  REJECTED at license/music gate. SupoClip fx_assets CC0 (Freesound HQ
  previews, peak -6 dBFS): provenance chain + too hot; narrower than
  sfx-kit/Kenney. REJECTED.

## Applied + measured in our template (no external audio/code)
Gap: only 4 sounds, one take each — repeated transitions machine-gun the
identical whoosh; manifest had no provenance hash.
templates/sfx-clean/make_sfx.py v2:
- `--seed N`: deterministic variant take (noise seed + slight pitch);
  seed 0 = original four sounds BYTE-IDENTICAL (cmp verified vs pre-change
  render: pop/tick/whoosh/ding identical).
- New `swipe` (0.18s short whoosh, sync_at 0.098s) and `thud` (0.22s soft
  140->55Hz landing hit, sync_at 0.005s), peak -12 dBFS like the rest.
- sfx.json now carries seed + per-file sha256 (provenance).
Head-to-head old vs new, same guard:
- determinism: seed0 rendered twice, 6/6 files byte-identical.
- variant distance seed0 vs seed1 waveform correlation: whoosh -0.018,
  swipe -0.003, pop 0.124, thud 0.553, tick 0.787 (same duration/peak/
  RMS class, audibly different take; tick stays closest by design).
- sfx_guard: 18/18 pass (6 sounds x seeds 0/1/2), 0 defects.
Rule: one seed per transition in a Reel (seed = transition index), place
at moment - sync_at_s; human ear still judges "reads as music".
