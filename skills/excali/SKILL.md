---
name: excali
description: Create or refine an Obsidian Excalidraw drawing in the vault house style. Use for any .md file with `excalidraw-plugin:` frontmatter, or on "excalidraw", "draw a diagram", "畫圖", "畫一張", "整理這張圖".
---

# excali

Read `${CLAUDE_PLUGIN_ROOT}/references/excali-principles.md` first. Every drawing follows it.

Scripts are in `${CLAUDE_PLUGIN_ROOT}/scripts/excalidraw/` (`$X` below). Run them from the
vault root. Obsidian must be open. Drawing paths are vault-relative.

## Create a drawing

1. **Plan.** Sketch the regions as an ASCII grid: region, column, heading, and role color.
   Check principle 1: one idea per region.
2. **Write the layout script** as a `.js` file in the scratchpad. `ea` and `kit` are in
   scope, `await` works, and the script must not call `ea.create`. Kit API:
   `${CLAUDE_PLUGIN_ROOT}/references/excali-kit.md`. Place every block from the returned
   sizes (`block.bottom + kit.TOKENS.blockGap`), never from guessed numbers.
3. **Draw:** `python3 $X/draw.py layout.js "<folder>/<name>.excalidraw.md" <scratchpad>/<name>.png`.
   It builds the drawing, prints the lint result, and renders the PNG. If the file exists,
   pick another name or refine that drawing as below. Never pass `--overwrite` on the first run.
4. **Fix and look.** Fix every `ERROR` in the layout script. Fix `WARN` lines unless the rubric
   says the case is intended. With no `ERROR` left, Read the PNG and score it with
   `${CLAUDE_PLUGIN_ROOT}/references/excali-rubric.md` as a strict reviewer. For each check,
   first look for its listed failure examples.
5. **Repeat** step 3 with `--overwrite`, because Claude created this file in this session.
   Stop at 10/10 or after 4 rounds. Report what still fails.

## Refine an existing drawing

1. **Dump:** `python3 $X/lint.py "<drawing>" --dump` lists every element with its text,
   position, and link. Also run `python3 $X/render.py "<drawing>" <scratchpad>/before.png`
   and look at the PNG.
2. **Rewrite it as a layout script.** Keep all content: every text, formula, relation, and
   element `link` such as `[[Note]]`. Set each link again with
   `ea.getElement(block.id).link = '[[Note]]'`. Change only the layout.
3. **Draw a draft first:** use the path `<folder>/<name>.draft.md`, then follow steps 3 to 5 above.
4. **Replace.** Ask the user before this step, unless Claude created the original earlier in
   this session. Then run `draw.py` on the original path with `--overwrite` (the old file goes
   to the system trash), and trash the draft with `obsidian delete path="<draft>"`.
