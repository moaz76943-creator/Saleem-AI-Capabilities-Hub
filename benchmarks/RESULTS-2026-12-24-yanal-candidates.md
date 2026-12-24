# Yanal Abu Al Hala candidates — comparison evaluation 2026-12-24

Page: 13 posts only from 2026-12-13 (new page). Candidates evaluated head-to-head
against what we have; duplicate ≠ reject, better/wider wins with measured evidence.

## Added tested
- **Unslop (theclaymethod) TESTED 70 narrow** — MIT skill + stdlib Python scanners.
  Isolated clone commit 0f4a07f. Unified sample: English AI-slop paragraph →
  5 violations (4 hard/1 soft, exit 1); clean English → 0 (exit 0);
  Arabic slop → 0 (blind, English only). Scanner has no network calls.
  Wider than Humanizer (wait queue, prompt-only) because deterministic CI gate;
  same English-only limit. contribute.py/teach publish snippets — banned, never run.

## Added under review (no score)
- **Astryx (Meta) UNDER_REVIEW** — MIT design system, 150+ React 19 components,
  agent CLI/manifest, beta 0.7.x. Wider than shadcn-ui (UNDER_REVIEW) on agent
  tooling, but beta + React 19/StyleX lock-in. NOT tested: the npm CLI tarball
  (7.1MB) failed an execution-risk check and was deleted unopened.
  Test only with owner approval in sandbox. Registry slot used: under-review 62→63 of cap 64.

## Already ours (no change)
- **Superpowers** — already registered DEPRECATED (obra-superpowers, MIT).
- **MarkItDown** — already TESTED 80 (microsoft/markitdown, MIT).
- Graphify / Hallmark / Impeccable / GSAP / Obsidian — already ours or wait queue per brief.

## Rejected by comparison
- **Hairline** — flat 1px isometric line figures reacting to pointer, single HTML.
  Conflicts with Reels format ban (flat/programmatic drawings; no pointer in video);
  narrower than Manim/three.js/vawe. Source not fetched: the search result naming
  it was safety-flagged, so license/source remain unverified by us.
- **human-writing skill** — at least 4 distinct same-name skills (different authors,
  one tied to a named person's voice, some detector-evasion framed); no confirmed
  original. Narrower than Unslop TESTED 70 + Humanizer queue. English only.
- **Claude 3D Builds** — official launch page: beta on Pro/Max/Ultra plans only.
  Paid, fails truly-free gate. Free route: Blender / code CAD.

Registry 262→267, under-review 63/64.
