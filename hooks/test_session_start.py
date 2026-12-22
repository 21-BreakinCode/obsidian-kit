"""Self-check for hooks.json and session-start.py: python3 test_session_start.py"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HOOKS_DIR = Path(__file__).resolve().parent
CHINESE_RULE = "用標準繁體中文撰寫技術文件"

events = json.loads((HOOKS_DIR / "hooks.json").read_text(encoding="utf-8"))["hooks"]
commands = [hook["command"] for groups in events.values() for group in groups for hook in group["hooks"]]
assert list(events) == ["SessionStart"], f"only SessionStart may start a process: {list(events)}"
assert commands == ['python3 "${CLAUDE_PLUGIN_ROOT}/hooks/session-start.py"'], commands


def run_hook(cwd: Path, **extra_env: str) -> str:
    completed = subprocess.run([sys.executable, str(HOOKS_DIR / "session-start.py")], input=json.dumps({"cwd": str(cwd)}),
                               env={**os.environ, **extra_env}, capture_output=True, text=True, check=True)
    return completed.stdout


def added_context(cwd: Path, **extra_env: str) -> str:
    output = json.loads(run_hook(cwd, **extra_env))["hookSpecificOutput"]
    assert output["hookEventName"] == "SessionStart"
    return output["additionalContext"]


with tempfile.TemporaryDirectory() as temp:
    project = Path(temp)
    assert run_hook(project) == "", "silent outside a vault"
    nested_vault = project / "Zettelkasten"
    (project / ".obsidian").mkdir()
    (nested_vault / ".obsidian").mkdir(parents=True)
    for folder in (project, nested_vault):
        context = added_context(folder, OBSIDIAN_KIT_MANDARIN="1")
        assert "obsidian help <cmd>" in context and "defuddle parse <url> --md" in context
        assert CHINESE_RULE in context
    assert CHINESE_RULE not in added_context(project, OBSIDIAN_KIT_MANDARIN="0"), "the off switch must win"

print("test_session_start: all passed")
