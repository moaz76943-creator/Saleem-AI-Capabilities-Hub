# RESULTS 2026-12-24 — hook first-frame check + mobile-mcp resolution

## Hook check (capability 2: instant visual hook, open question)
`templates/hook-2s/hook_check.py` (ours, MIT, stdlib+ffmpeg): first-frame
blank/black, top text-band contrast, busy bottom UI zone, static 0–2s
(aHash), question >9 words / not a question. Pixel/text facts only;
beauty and true comprehension stay a human/peer gate.

Simulation A/B, seeded defects (540×960 proxies, 2026-12-24):
- good hook_template render: PASS (std 37.5, top-band std 35.3,
  bottom edges 0.0, motion 8, 3-word question)
- static control: flagged static hook (motion 0)
- black opening: flagged blank + near-black + low contrast + static
- busy bottom UI zone: flagged (edge density 0.047; threshold lowered
  0.06→0.025 after the first run missed it, clean variant stays 0.0)
- pale low-contrast opening: flagged low top-band contrast (std 0.0)
- 12-word non-question on the good render: flagged both text defects
- unreadable/missing file: flagged, never a pass

Limit: aHash motion is coarse — a small moving box scored 0. Treat
"static" as "no large visual change", verify small motion by eye.

## mobile-mcp UNDER_REVIEW → TESTED 72 (narrow)
Oldest resolvable pending (audar-tts stays behind the human-listening
gate, not removed). Isolated `/tmp` install, `--ignore-scripts`:
`@mobilenext/mobile-mcp@1.0.23`, Apache-2.0, no postinstall in its own
package.json, 131 packages / 105MB. Stdio MCP initialize + tools/list
succeeded: server `mobile-mcp 1.0.23`, 37 tools. No device connected.
Cloud-login/remote-device tools are present and excluded; emulator or
test device only, never the owner's phone. Score capped at 72 until a
real emulator action is tested. Install deleted after the test.
