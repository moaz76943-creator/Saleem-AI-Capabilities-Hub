# Internal dead-air gate — 2026-12-25 (axis: editing/transitions)

## Gap found in real files
hook_check gated audio onset and dead tail, never the middle.
Measured 6 real English Reels at -30dB (voice gaps under quiet SFX;
at -40dB almost nothing shows): domino-chain 0.79s at 2.42s right
after the hook + 0.44s at 21.37s; spinning-top 1.01s at 27.11s;
suction-cup 4 natural sentence pauses ~0.43-0.46s; slinky and
rubber-band none >0.35s; jar-lid 1.19s is tail (already gated).

## External candidates (live search, duplicate rule)
Cliprithm / local-video-studio / SnipFlow / MarioRodrigues10-shorts:
silence-removal GUI/desktop editors. Head-to-head vs what we run
(auto-editor TESTED 84 + ffmpeg silencedetect): they add a GUI and
a second editing stack for a measurement ffmpeg already makes;
none gates a finished Reel file fail-closed. REJECTED as adoption;
transferable part adopted: RMS-valley/breathing-room practice
(keep ~0.3s air, cut points off word endings) -> our threshold
design below. No installs, no accounts.

## Change (ours, MIT, stdlib+ffmpeg)
hook_check.py: internal silence spans at -30dB/d=0.2, excluding
lead/tail 0.35s (own gates). Defect >0.55s internal dead air with
named time; 0.35-0.55s spans reported as metrics
(internal_silence_spans, max_internal_silence_s), not defects --
suction's sentence pauses stay legal. silence_spans() gained
noise/min_d params and -vn (audio-only decode).

## Head-to-head, same files
Old gate: 0/2 internal defects seen (domino, spinning-top passed
the audio channel). New: 2/2 flagged with times; suction/slinky/
rubber-band no dead-air defect; jar-lid tail still dead-tail only,
not double-counted internal. Planted synthetics 3/3: 0.8s gap at
3s FAIL, 0.3s gap PASS, 0.8s tail gap not internal (tail metric).

Limits: -30dB assumes voice-forward mix at ~-15 mean volume
(measured on all 6); a quiet-SFX-only intentional pause >0.55s
will flag and must be justified/filled. Threshold is a production
rule, not viewer-retention proof. Next axis: clean SFX.
