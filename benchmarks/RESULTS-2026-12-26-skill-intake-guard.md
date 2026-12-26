# Templates/skills/MCP 2026-12-26 13:14 — skill intake guard

Live candidates documented no-add (wrong domain / unsafe install shape):
- YAF61/reelforge (MIT, created 2026-12-05): interview/podcast -> captioned
  shorts, speaker crop. Faces/talking-head domain, banned here; narrower
  than locked engine + caption_guard.
- MMhaidra/edit-reel (MIT): talking-head editor skill, installs via
  `curl -fsSL .../install.sh | bash`, -11.5 LUFS, ambient bed/music shape.
- xniperbuilds/ripclips (MIT): downloads others' YouTube via yt-dlp,
  face-tracking crop — copyright + faces, wrong domain.
- s0shaw/ffmpeg-mcp (MIT): own docs warn anyone knowing the HTTP endpoint
  can read/write workspaces and run ffmpeg — custody risk, no-add.
- kajisho5/ffmpeg-skill, KyaniteLabs/kinocut, MakeMyClip/editor: already
  in library record, verdicts stand.

Gap applied independently: scripts/install_skill.py copied a whole skill
tree with no content scan — symlinks escape the tree (copytree copies
target contents), scripts unchecked for secret access / remote-code exec.
New scripts/skill_intake_guard.py (also system-gate copy), wired into
install_skill.py: defects refuse copy even in dry-run, doc mentions warn.

Head-to-head planted: old installer accepted all; new guard FAIL 5/5
(curl|bash, ~/.ssh read, symlink -> /etc, requests.post files= exfil,
base64 -d | sh), good PASS, doc-warning PASS (2 warnings), internal
symlink PASS. Real own custom-skills 15/15 PASS, 0 false positives.
install_skill dry-run reels-visual-critic exit 0; validate_library OK,
registry unchanged 308.
