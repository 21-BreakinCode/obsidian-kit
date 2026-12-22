# Card Format

Rules and template for the atomic Zettelkasten cards `pick-up` produces.

## Hard rules

- **Each card has a note-type.** Phase 3 of the skill says when a card is a `concept` and when it is a `takeaway`. Choose the type before you display the card. Take its required parts (frontmatter, claim, file name, map link) from `${CLAUDE_PLUGIN_ROOT}/references/note-formats.md`. The template below shows a `concept`.
- **One concept per card.** A topic with two concepts becomes two cards.
- **≤50 lines per card**, including the tag line and links, but not the frontmatter. If a card exceeds 50 lines, split the concept or tighten the body. Never ship a >50-line card.
- **Atomic & reusable.** Capture the idea, not the play-by-play. A card must still make sense months later, out of this session's context.

## Tags

- A slash-namespaced tag, for example `#domain/<area>` or `#lang/<lang>`, is the preferred form.
- Take tags only from the `## Allowed` table of the taxonomy file (`taxonomyPath` in `.obsidian-kit.json`). If no tag fits, propose one, mark it as new below the card, and get the user's approval before you save it. When the vault is unavailable, fall back to inferred namespaces.

## Links

- At least 2 `[[wiki-links]]` per card.
- When a link target matches an existing vault card title, use that exact title.
- When no match exists, propose a plausible title (a future card).

## Sources

- Up to 3 web sources per topic, distributed across that topic's cards where relevant.
- Only sources you actually fetched and confirmed relevant. If there are none, omit the `Sources:` line.

## Session case

- Every card includes a `> [!example] From this session` callout (1–2 lines) tying the concept to the concrete case that surfaced it here.

## Card template

```markdown
---
note-type: concept
---
#domain/<area> #domain/<subarea>

## <Concise, specific, searchable title>
**<The claim of the card, in one sentence>**

<body — the single concept, tight: bullets / one short code block / a small table>

> [!example] From this session
> <1–2 lines — the concrete case that surfaced this>

Related: [[Existing Vault Card]], [[Another Topic]]
Sources: <url1>, <url2>
```

## Output wrapper

Display all cards in the terminal like this:

```
🗂  Zettelkasten cards
Target: <the `typeFolders` folder for the card's note-type, from `.obsidian-kit.json`>

═══════════════════════════════════════════════
Filename: <Card 1 Title>.md
═══════════════════════════════════════════════
<card 1 markdown>

═══════════════════════════════════════════════
Filename: <Card 2 Title>.md
═══════════════════════════════════════════════
<card 2 markdown>

— end (<N> cards) —

💡 To save a card by hand, copy its block into a new .md file in the Target folder. Filename is shown above each block.
```
