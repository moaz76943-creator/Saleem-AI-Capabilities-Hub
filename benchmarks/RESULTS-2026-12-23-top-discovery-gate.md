# Top-discovery gate + oxipng — 2026-12-23 21:26 cycle

Capability served: (1) topic/tool discovery quality + (5) measurement.
Gap: daily discovery presented noise as "exceptional", wasting review
budget that should test the best tool per Reel capability.

## Defect measured (replay of today's catalog/DAILY_TOP.md, 8 lines)
- nexu-io/openmotion listed twice (two topics, no within-run dedupe)
- hypit + lemo-opuscar listed with NOASSERTION license (both already
  documented rejected in earlier cycles)
- bilibili/GPT-SoVITS listed: voice cloning (owner ban on cloned voices)

## Fix: scripts/daily_top_tools.py filter_candidates() pure gate
Within-run dedupe by full_name; NOASSERTION/UNKNOWN license dropped;
bad keywords += voice cloning / face swap / clone any viral; dropped
counts printed in DAILY_TOP footer. Regression test DailyTopGate.

A/B replay same 8 entries: before 8 listed -> after 4 kept
(unsloth, Graphite, FunASR, openmotion), dropped
{duplicate:1, bad_keyword:2, unclear_license:1} = 50% noise removed.
Live rerun: 4 kept, filtered {duplicate:2, known:11, bad_keyword:2,
unclear_license:1}. No addition: unsloth/openmotion documented no-add
earlier; Graphite = heavy design app duplicating design tools, no proven
gap; FunASR duplicates whisper ASR, Arabic unproven. Stars = signal only.

github_stars top-discovery: awesome-lists only (build-your-own-x,
awesome, awesome-selfhosted, awesome-python, ossu) — leads, not tools;
no candidate serves a Reel capability gap. No weaker addition.

## Pending resolved before addition: oxipng TESTED 76
Isolated /tmp, release v10.2.1 musl binary 528KB, sha256
1813750ef592c5350ca79c88f98b2c0876d05c826dc7156245256d4255c1ad17, MIT
LICENSE in tarball. Proxy 540x960 hook frame PNG:
orig 5198B | PIL optimize 4098B | -o2 3641B 1.07s | -o4 3027B 6.46s
(-42% vs orig, -26% vs PIL) | -o6 3027B 23.38s (zero gain, 4x time).
Pixels md5-identical at every level (lossless proven). Score capped:
narrow utility, single synthetic frame, slow high levels. Default -o4.
Oldest pending audar-tts stays candidate (human listening gate), never
removed for non-use.
