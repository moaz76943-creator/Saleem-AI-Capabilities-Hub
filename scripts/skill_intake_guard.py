#!/usr/bin/env python3
"""Skill/MCP intake guard (2026-12-26, templates/skills/MCP axis).

Lesson from live candidates: edit-reel installs via `curl ... | bash`,
s0shaw/ffmpeg-mcp warns anyone with its HTTP endpoint can read/write the
workspace, reelforge/ripclips are interview/face repurposing (wrong domain).
Our install_skill.py copies a whole skill tree with NO content scan:
a symlinked file/dir escapes the tree (copytree copies target contents),
and scripts are never checked for secret access or remote-code execution.

Usage: skill_intake_guard.py SKILL_DIR [...] -> JSON per dir, exit 1 on FAIL.
Fail-closed defects:
  - symlink whose resolved target is outside the skill dir (escape), or broken
  - pipe-to-shell: curl/wget ... | bash/sh/python, irm|iex
  - decode-exec: base64 -d | sh, eval/exec of fetched/decoded content
  - secret paths: ~/.ssh, .env, credentials, id_rsa, .aws, keychain, cookies
  - destructive: rm -rf on absolute/home paths, mkfs, dd of=/dev
  - exfil shape: network POST/upload combined with reading local files in
    the same script (requests.post + open(, curl -F/-d @file, scp/rsync to host)
Docs (.md) mentioning a pattern as a warning are WARNING, not defect;
executable/script files (.py/.sh/.js/.ts/.ps1/no-ext shebang) are defects.
"""
import json, os, re, sys

SCRIPT_EXT = {".py", ".sh", ".bash", ".js", ".mjs", ".ts", ".ps1", ".rb", ".pl"}
RULES = [
    ("pipe-to-shell", re.compile(r"\b(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(bash|sh|zsh|python3?|node)\b|\birm\b[^\n|]*\|\s*iex\b", re.I)),
    ("decode-exec", re.compile(r"base64\s+(-d|--decode)[^\n|]*\|\s*(bash|sh|python)|eval\s*\(\s*(requests|urllib|base64|bytes\.fromhex)|exec\s*\(\s*(requests|urllib|base64)", re.I)),
    ("secret-path", re.compile(r"~/\.ssh|\.ssh/id_|id_rsa|~/\.aws|\.env\b|credentials(\.json)?\b|keychain|Login Data|cookies\.sqlite", re.I)),
    ("destructive", re.compile(r"rm\s+-rf\s+(/|~|\$HOME)|\bmkfs\b|dd\s+[^\n]*of=/dev/", re.I)),
    ("exfil-upload", re.compile(r"curl\s+[^\n]*(-F\s|--form\s|-d\s*@|--data-binary\s*@)|requests\.post\s*\([^\n]*files\s*=|scp\s+[^\n]*@|rsync\s+[^\n]*@", re.I)),
]

def is_script(path):
    if os.path.splitext(path)[1].lower() in SCRIPT_EXT:
        return True
    try:
        with open(path, "rb") as f:
            return f.read(2) == b"#!"
    except OSError:
        return False

def scan(root):
    root = os.path.abspath(root)
    defects, warnings = [], []
    if not os.path.isdir(root):
        return {"dir": root, "verdict": "FAIL", "defects": ["not a directory"], "warnings": []}
    real_root = os.path.realpath(root)
    for dirpath, dirnames, filenames in os.walk(root):
        for name in dirnames + filenames:
            p = os.path.join(dirpath, name)
            if os.path.islink(p):
                target = os.path.realpath(p)
                if not os.path.exists(p):
                    defects.append(f"broken symlink: {os.path.relpath(p, root)}")
                elif os.path.commonpath([target, real_root]) != real_root:
                    defects.append(f"symlink escapes skill dir: {os.path.relpath(p, root)} -> {target}")
        for name in filenames:
            p = os.path.join(dirpath, name)
            if os.path.islink(p) or os.path.getsize(p) > 2_000_000:
                continue
            try:
                text = open(p, encoding="utf-8", errors="strict").read()
            except (OSError, UnicodeDecodeError):
                continue
            rel = os.path.relpath(p, root)
            script = is_script(p)
            for label, rx in RULES:
                m = rx.search(text)
                if m:
                    msg = f"{label} in {rel}: {m.group(0)[:80]!r}"
                    (defects if script else warnings).append(msg)
    return {"dir": root, "verdict": "FAIL" if defects else "PASS",
            "defects": defects, "warnings": warnings}

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    bad = 0
    for d in sys.argv[1:]:
        r = scan(d)
        print(json.dumps(r, ensure_ascii=False))
        bad += r["verdict"] == "FAIL"
    sys.exit(1 if bad else 0)
