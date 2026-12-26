# RESULTS 2026-12-26 — editing/transitions: flicker/strobe gate

Candidates (live search 2026-12-26): clipcheck (MIT, klakix-ai, published
2026-11-26, v0.1, pip-from-GitHub only) documented no-add — new publisher,
OpenCV dependency, and 6 of its 7 checks (frozen/cuts/black/letterbox/
loudness/VFR) duplicate our precheck + system-gate guards; its one new
signal, background flicker (8x8 block luma, moving-median detrend, sign
flips; warn >=2 & flips>=5%, fail >4 & >=30%), applied independently
below. Vedit (MIT, updated 2026-12-25, 27 transitions) verdict stands
(documented no-add 2026-12-25; talking-head/Ken Burns core). AutoShorts
verdict stands (auto-post custody). cappus (MIT) documented no-add —
CapCut desktop drafts + music beat-sync, wrong domain. video-ci-gates
(2026-12-19) documented — frozen/timing overlap; its BT.709/601 colour
matrix proof is a measurement-axis lead, not editing.

Gap proven: no flicker check existed anywhere (precheck freeze/silence,
seam one-frame spike, black sustained). A planted +-14-luma 15 Hz global
strobe (2.0-3.5s) passed seam_guard PASS and black_segment_guard PASS.

Built system-gate/flicker_guard.py (independent): one decode 96x160 gray,
8x8 blocks, caption band y62-82% excluded, moving-mean detrend (15f),
per 0.5s window a block flickers when p75|frame-diff|/2 >= 4 and diff
sign flips >= 40%; defect at >=25% blocks (global) or >=10% strong
(>=8, local shimmer); isolated-spike cuts skipped, sustained high MAD
is NOT a cut (excluding it blinded v1 to strobe itself — caught planted).
Two measurement traps caught by the planted set: moving-MEDIAN detrend
of an alternating series flips phase each frame and doubles amplitude
(mild +-2 read 4.7, false FAIL); mean|residual| under-reads one phase.

Head-to-head planted (5s, moving hero, textured bg): good PASS,
global strobe FAIL blocks100% strong100% amp15.1, local quadrant
flicker FAIL blocks33% strong25-31% amp16.8, mild +-2 PASS, hard cut
PASS, +60 brightness ramp PASS, caption-band strobe PASS (excluded).
Old guards on global strobe: seam PASS, black PASS (blind). Real honey
v2/v3/v6/v7: PASS, worst window 0% blocks, 0 false positives.
Limits: flicker below +-4 luma or slower than ~2 flips/0.5s window
passes by design; intentional strobe effects are banned in our format,
so no exemption list. Registry unchanged (gate, not a candidate add).
