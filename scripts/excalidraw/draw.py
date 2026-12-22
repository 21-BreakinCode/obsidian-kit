"""Build, lint, and render a drawing in one command.

Usage (from the vault root): python3 draw.py <layout.js> <vault-relative drawing .md> <output.png> [--overwrite]
Exit 0 = clean or warnings only, 2 = lint errors (the PNG still exists), 1 = a step could not run.
"""
import argparse
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
LINT_ERRORS = 2


def run_step(script_name: str, *step_args: str) -> int:
    return subprocess.run([sys.executable, str(SCRIPT_DIR / script_name), *step_args]).returncode


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("layout_js")
    parser.add_argument("drawing_path")
    parser.add_argument("output_png")
    parser.add_argument("--overwrite", action="store_true")
    cli = parser.parse_args()

    overwrite_flag = ["--overwrite"] if cli.overwrite else []
    if run_step("build.py", cli.layout_js, cli.drawing_path, *overwrite_flag) != 0:
        return 1
    lint_status = run_step("lint.py", cli.drawing_path)
    if lint_status not in (0, LINT_ERRORS):
        return 1
    if run_step("render.py", cli.drawing_path, cli.output_png) != 0:
        return 1
    return lint_status


if __name__ == "__main__":
    sys.exit(main())
