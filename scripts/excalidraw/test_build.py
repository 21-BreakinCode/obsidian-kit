"""Self-check for the build JavaScript: python3 test_build.py (needs node)"""
import json
import subprocess

from build import CREATE_DRAWING_JS

FAKE_OBSIDIAN_JS = """
const calls = [];
const args = {drawingPath: 'd.md', overwrite: %(overwrite)s, theme: 1, folder: '.', fileName: 'd.md'};
const app = {vault: {getAbstractFileByPath: () => ({path: 'd.md'}), trash: async () => calls.push('trash')}};
const ea = {reset() {}, setTheme() {}, getElements: () => [1], create: async () => { calls.push('create'); return 'd.md'; }};
const kit = {placeLabels() {}};
(async () => { %(body)s })()
  .then(() => console.log(JSON.stringify({calls, error: null})))
  .catch(error => console.log(JSON.stringify({calls, error: error.message})));
"""


def run_build(layout_js: str, overwrite: bool = True) -> dict:
    body = CREATE_DRAWING_JS % {"kit": "", "layout": layout_js}
    script = FAKE_OBSIDIAN_JS % {"overwrite": json.dumps(overwrite), "body": body}
    completed = subprocess.run(["node", "-e", script], capture_output=True, text=True, check=True)
    return json.loads(completed.stdout)


failed_layout = run_build("throw new Error('bad layout');")
assert failed_layout == {"calls": [], "error": "bad layout"}, failed_layout

assert run_build("") == {"calls": ["trash", "create"], "error": None}

no_overwrite = run_build("", overwrite=False)
assert no_overwrite["calls"] == [] and "pass --overwrite" in no_overwrite["error"], no_overwrite

print("test_build: all passed")
