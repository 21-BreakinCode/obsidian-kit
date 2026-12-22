---
name: bases-pitfalls
description: Known traps of Obsidian Bases. Use when a .base view shows 0 results, a kanban count looks wrong, or `obsidian base:query` hangs.
user-invocable: false
---

# Bases pitfalls

Obsidian 1.14 shows these behaviors.

**A view that filters on `this.file` shows 0 results.** If you open the `.base` file directly, `this` is the base file, not a note that embeds it. Put a view without `this`, such as "All cards", first in the `views` list. An open tab keeps its last view, so after you reorder the views, close the tab and open it again.

**Kanban DOM counts are too low.** A kanban view renders only the columns in the viewport, so a count of the column or card elements in the DOM misses the rest. Read the "N results" header, or list the files with `obsidian base:query file=<name>.base view="<view>" format=paths`.

**`obsidian base:query` can hang for minutes.** A run in the background, for example from a subagent, can leave a live process. Before you report that nothing runs, look for a leftover process, for example with `pgrep -fl 'base:query'`.

For the Bases syntax, see https://help.obsidian.md/bases/syntax.
