# Beat cadence guard + MCP memory server — 2026-12-24 (hook-2s cycle)

Capability served: 2 (hook understood instantly) + 4 (meaning changes
every ~2.5s). Gap: hook_check measured motion only inside 0-2s; a Reel
could hook well then sit static 2-8s (slideshow middle / no reveal
beat) and pass every gate.

## Implemented (ours, MIT, stdlib+ffmpeg)
`templates/hook-2s/hook_check.py` beat_cadence(): aHash every 0.5s,
beat = cumulative distance >=6 from stretch-start frame (slow
continuous motion still beats). Defects: no second beat in 2-5s
window (distance <6), longest static stretch >3.0s anywhere.
Metrics: beat_times_s, longest_static_stretch_s,
second_beat_distance_2_5s.

## Simulation (ffmpeg-generated, synthetic — not viewer evidence)
- 20 good clips (scene change every 2s, varied palettes/seeds):
  0 beat false positives.
- True-static seeded defects (solid color + box segments):
  static middle 4s -> beats [0,2,6,8], longest 4.0, second 0, both
  defects; no-second-beat (static 2-8s) -> longest 6.0, both defects;
  all-static 10s -> longest 9.5, both defects; good control beats
  [0,2,4,6,8], longest 2.0, second 13, no beat defect.
- Slow continuous zoom 10s: beats every ~2s, longest 2.0, second 12,
  no false defect (cumulative distance works).
- Honest limit: first gradient seeds animated internally, so "static"
  gradient clips still beat at 4/6/8s; re-seeded with truly static
  frames above before judging. Thresholds are production rules
  (change ~2.5s), not measured viewer retention.

## Pending resolved before adding: mcp-reference-servers TESTED_NARROW 74
kenney-ui-audio download blocked (403 from kenney.nl), qdrant release
lookup empty (unauthenticated GitHub API limit) — both stay
UNDER_REVIEW, no removal. Tested instead, isolated in /tmp:
@modelcontextprotocol/server-memory 2.2.4 via npx (40MB npm cache,
MEMORY_FILE_PATH sandbox): initialize OK, 9 tools, Arabic entity
create_entities + search_nodes exact roundtrip, local JSON file, no
network after install. Score covers the memory server only;
filesystem/git/fetch servers remain untested HIGH RISK (scope risk).
Overlaps our own memory system: conditional, not primary.
Pending 65 -> 64, cap 66 -> 65.

## Discovery
github_stars hooks: top are registered (rea-video, pyscenedetect,
reelbench-skills) or waitlist (VideoPipe/claude-real-video need LLM
vision, duplicate critic function) — no addition. daily_top_tools
refreshed.
