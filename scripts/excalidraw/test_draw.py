"""Self-check for the step order and exit codes of draw.py: python3 test_draw.py"""
import sys

import draw


def run_draw(statuses: dict, *flags: str) -> tuple:
    calls = []

    def fake_step(script_name: str, *step_args: str) -> int:
        calls.append((script_name, *step_args))
        return statuses.get(script_name, 0)

    draw.run_step = fake_step
    sys.argv = ["draw.py", "layout.js", "d.md", "out.png", *flags]
    exit_code = draw.main()
    return exit_code, calls


BUILD, LINT, RENDER = ("build.py", "layout.js", "d.md"), ("lint.py", "d.md"), ("render.py", "d.md", "out.png")

assert run_draw({}) == (0, [BUILD, LINT, RENDER])
assert run_draw({}, "--overwrite") == (0, [(*BUILD, "--overwrite"), LINT, RENDER])
assert run_draw({"build.py": 1}) == (1, [BUILD]), "a failed build stops the run"
assert run_draw({"lint.py": 2}) == (2, [BUILD, LINT, RENDER]), "lint errors still give a PNG"
assert run_draw({"lint.py": 1}) == (1, [BUILD, LINT]), "a lint that could not run stops the run"
assert run_draw({"render.py": 1}) == (1, [BUILD, LINT, RENDER])

print("test_draw: all passed")
