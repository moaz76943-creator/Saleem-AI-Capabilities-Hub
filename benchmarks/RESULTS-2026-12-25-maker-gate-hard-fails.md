# Maker gate hard fails + VoiceStudio quarantine (2026-12-25, viral-reels-makers cycle)

Capability served: (2) hook understood in first 2s + (5) measured repair.
Question: what do I need for a million-view Reel? A maker whose output
cannot silently pass with a black hook frame, clipping peaks, or no
audio at all.

## Gap measured before fix
`scripts/reels_critique.py` learned silent/clipping/black-hook defects
2026-12-25, but `templates/viral-reels-makers/maker_gate.py` verdict
never read `has_audio` / `first_frame_mean` / `true_peak_dbtp`.
Planted verdict dicts (otherwise PASS): black-hook (mean 0), clipping
(+2.3 dBTP) and no-audio all returned **PASS** — 3/3 blind.

## Fix + after
Gate now hard-REJECTs: `has_audio is False`, `first_frame_mean < 12`
(same threshold as critique; saturated blue ~16 must not false-fire),
`true_peak_dbtp > -1.0`. After: 3/3 planted REJECT, good control
(mean 120, TP -1.5, audio present) still PASS, 0 false fire.
Regression locked in `tests/test_skills.py::MakerGate`.

## Pending resolved before any addition: voicestudio -> QUARANTINED
No code executed. Official `LICENSE-NOTICE.md` (debpalash/VoiceStudio,
read via GitHub code search 2026-12-25) confirms default
`k2-fsa/OmniVoice` pretrained weights are **CC-BY-NC** with separate
Boson Higgs Audio 2 / Meta Llama terms in `audio_tokenizer/LICENSE`.
Monetized output on the default path is forbidden, so the entry fails
the truly-free/commercial gate as shipped. QUARANTINED, not deleted:
re-review only with a named commercially-cleared weight set, each
license layer verified separately. UNDER_REVIEW 59 -> 58, cap 59 -> 58.

## Registry data defect fixed
26 entries carried hyperframes' install command copy-pasted
(`npx hyperframes init`) — an agent following those cards would install
the wrong tool. All 26 reset to honest UNKNOWN/audit-first text, and
`scripts/validate_library.py` now errors if a non-hyperframes entry's
installation_method mentions hyperframes. Count 27 -> 1 (hyperframes
itself).

## Live search
`github_stars --domain viral-reels-makers`: MoneyPrinterTurbo /
HyperFrames / OpenMontage / rea-video / Wan registered; hypit
NOASSERTION + face-swap documented-rejected; Pixelle-Video / OpenMotion
documented no-add (paid-model funnel / duplicate). No addition, no
exceptional candidate for the owner.
