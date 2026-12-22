#!/usr/bin/env python3
"""SessionStart: in an Obsidian vault, add the obsidian CLI primer and the Traditional Chinese writing rules.

Set OBSIDIAN_KIT_MANDARIN=0 to leave out the Chinese rules.
"""
import json
import os
import sys
from pathlib import Path

HOOKS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(HOOKS_DIR.parent / "scripts"))
from common.vault import VaultConfigError, find_vault_root  # noqa: E402

PRIMER = """This project is an Obsidian vault (obsidian-kit).
- The `obsidian` CLI is the source of truth for vault operations. If unsure or a command fails, run `obsidian help <cmd>`.
- It exits 0 even on failure: read the output for `Error:`.
- read: read, search, search:context, outline, links, backlinks, tags, properties
- write: create, append, prepend, property:set, property:remove
- organize: move, rename, delete (delete moves to trash; wikilinks auto-update)
- After files were written outside Obsidian, wait a few seconds for re-indexing before `move`/`rename` on notes they link to. After any move, grep the changed files for `[[...[[` or the old link name.
- recover: history, history:read, history:restore, sync:history, sync:restore, diff
- inspect: orphans, deadends, unresolved, vault, file, wordcount
- develop: eval, dev:screenshot, dev:errors, dev:console, plugin:reload
- Before a bulk write, list the files you will change. Undo is `obsidian history:restore`.
- For a web page, prefer `defuddle parse <url> --md` over WebFetch (install: npm install -g defuddle)."""

try:
    find_vault_root(Path(json.load(sys.stdin).get("cwd", ".")))
except (json.JSONDecodeError, AttributeError, VaultConfigError):
    sys.exit(0)

context = PRIMER
if os.environ.get("OBSIDIAN_KIT_MANDARIN") != "0":
    context += "\n\n" + (HOOKS_DIR / "mandarin-rules.md").read_text(encoding="utf-8")
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": context}}))
