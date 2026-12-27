# Viral-reels-makers cycle 2026-12-27 07:26 — monochrome cap

Capability served: (2) hook understood instantly + (5) measure/repair.
Question: what do I need for a million-view Reel? Colour carries the
hook (golden honey); a desaturated export must not rank as clean.

Gap, planted A/B same honey-golden-v2 (85): re-encoded `hue=s=0`
keeps identical luma, so mean/hash/blur/audio checks all passed —
grayscale scored 85 = clean, zero caps. Second planted check same
cycle: 24kbps AAC audio already capped at 40 via true peak
(1.26 dBTP), so no audio-bitrate gate added (no proven gap).

Detector head-to-head: signalstats SATAVG (fps=2, 270x480) median
0.0 planted vs 33.42 clean v2, 24.11 v6, 19.44 v7 — clean separation
with a wide margin; threshold median <3 fires only on near-total
desaturation, muted-but-colour scenes pass.

Fix: `saturation_verdict` + `saturation_values` in
scripts/reels_critique.py, hard cap 40 via score_caps (reaches
maker_gate/simulate), `saturation_median` recorded. After, same
files: grayscale 85 -> 40 capped "monochrome/desaturated frames",
clean stays 85 (sat_median 33.42). Locked by
CritiqueSaturationVerdict test.

Simulation same cycle: simulate.py workers=2, 16 trials in 157.0s,
best proxy 40 capped by repeated scene — ffmpeg line stays primary,
no production claim. Accumulated 342 trials.

Oldest pending resolved before any addition: sdxl -> EXPERIMENTAL
unscored. Live web audit, no weights downloaded/run: CreativeML
OpenRAIL++-M permits commercial use/hosting, no revenue cap
(unlike SD3.5/Turbo Community License), Attachment A use
restrictions pass downstream; 2.6B UNet native 1024px, 8GB VRAM
practical floor, no GPU here so quality/speed vs Flow/Nano Banana
unmeasured; Flow stays primary; excellent tool kept, not removed
for non-use. UNDER_REVIEW 27->26, WIP cap 27->26. audar-tts stays
behind the human listening gate.

Live search github_stars viral-reels-makers: top all registered/
documented no-add (MoneyPrinterTurbo 150,969 / hyperframes 114,501 /
OpenMontage / hypit NOASSERTION face-swap / Pixelle-Video stale
2026-06 / video-shotcraft / Toonflow-app documented / brag /
rea-video 22,114 / openmotion). daily_top_tools: nothing
exceptional (known=11, documented_no_add=4, bad_keyword=2,
duplicate=2, unclear_license=1).

Registry 310 (26 UNDER_REVIEW); generate+validate 0 errors;
unittest 71 OK; golden 9 pass/3 skip.

Limit: calibrated on honey family only; intentional monochrome
artistic exports cap by design (owner spec is photoreal colour);
adds one fps=2 signalstats decode to critique.
