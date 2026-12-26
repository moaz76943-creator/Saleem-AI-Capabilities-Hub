# RESULTS 2026-12-26 — colour pixel-vs-label guard (measurement axis)

## Candidates (live search 2026-12-26)
- chromaverity 0.1.0 (Apache-2.0 per PyPI, pre-alpha): pixel-vs-label
  range check CT300-CT304 + label lint + MCP. Wheel downloaded for
  isolated test failed the execution-risk check, deleted unrun,
  documented no-add. Idea applied independently below.
- anbulang/video-ci-gates (MIT, 2026-12-18, 3 stars): BT.709 container
  tag audit duplicates precheck `color_bt709_limited_or_unspecified`;
  self-proving matrix needs source RGB (not available post-render);
  ink probe overlaps caption_guard. Documented no-add.
- charlie947 video-check skill: tag-only colour check, music-bed
  assumptions. Documented no-add.

## Gap measured
Precheck reads tags only. Planted full-range pixels retagged limited
(`h264_metadata=video_full_range_flag=0`, tags tv/bt709) pass the tag
check blind; players stretch again = crushed/clipped. Real honey
v5-v7 carry bt470bg (601) tags — tag check owns that; their pixels
measure correctly limited (worst reserved 0.0003-0.0049).

## Applied: system-gate/color_pixel_guard.py
Reserved luma codes (Y<16 or Y>235) fraction on frames every 90,
identity range conversion, native code values. Defect: labelled
tv/unknown and worst frame >1% reserved. Labelled pc = note (tag
check owns it). Fail-closed probe/decode. Matrix-from-pixels without
source RGB is not provable — stated limit, tag check covers label.

Head-to-head (same files, tag check vs new guard):
- good limited 709: tag PASS, guard PASS worst 0.0001
- full pixels labelled limited: tag PASS (blind), guard DEFECT 0.6849
- honey v3 (pc/yuvj): tag FAIL, guard NOTE worst 0.7179
- honey v5/v6/v7 (tv/bt470bg): guard PASS 0.0003/0.0003/0.0049
  (bright-frame x264 overshoot calibrates the 1% threshold; planted
  defect is 68x above it)

Registry unchanged (308), no candidate adopted.
