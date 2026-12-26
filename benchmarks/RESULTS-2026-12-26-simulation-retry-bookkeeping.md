# 2026-12-26 simulation: misuse-retry bookkeeping

Capability served: 5 (measure/repair) + 4 (scene-meaning variants ranked truthfully).
Question: what do I need for a million-view Reel? A simulation learner that
never crashes or learns from mislabeled trials.

Gap measured: planted variant silence_s=-1 fails ffmpeg render; the
misuse-retry renders corrected silence_s=0 and scores 100, but main() keyed
`seen` by the corrected variant and then looked up the requested key ->
KeyError crash, whole round lost. The corrected score would also have been
credited to the bad parameters.

Fix: trial() records requested_variant; new collect_results() keys results by
the rendered (corrected) variant and maps back to the requested one, marking
cached truthfully. Mutation now starts from corrected parameters only.

Before/after same planted sample: before KeyError; after requested silence
-1 -> rendered silence 0, score 100, no crash. Locked by
SimulateRetryBookkeeping unit test (incl. cached path).
Limit: one planted failure class; other render failures share the same path.

Pending resolved: roborazzi -> EXPERIMENTAL unscored (connector README audit
blob ecf8652, Apache-2.0, Robolectric Native Graphics screenshot testing;
no Java/Gradle in this VM, Arabic-RTL/render/RAM unmeasured; retest vs
Paparazzi when a JDK/Android project exists). Pending 45->44, cap 45->44.
Live search github_stars simulation: top all registered/documented
(rea-video/PySceneDetect/VideoPipe/claude-real-video/claude-video-vision/
reelbench), no addition. daily_top_tools: nothing exceptional
(known=11, documented_no_add=4).
