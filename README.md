# obsidian-kit

> One plugin for the vault: draw, format, tag

excali creates and refines Excalidraw drawings through ExcalidrawAutomate, lints the geometry, and reviews the real PNG render. format-note writes and checks notes by their note-type (map, concept, takeaway, literature, fleeting), with rules for ASCII diagrams and callouts. audit-tags finds false, duplicate, typo, and off-taxonomy tags and applies one approved rename plan with backups. session-wrap-up, session-recommend, and session-pick-up run when you type them, and turn a working session into take-aways and, after one approval, Zettelkasten cards in the vault. simple-mandarin writes and checks controlled Traditional Chinese. bases-pitfalls holds known traps of Obsidian Bases. A SessionStart hook primes Claude to treat the obsidian CLI as the source of truth. Vault opinions live in the vault file .obsidian-kit.json. No cross-plugin deps.

## Install

```bash
claude plugin install obsidian-kit@21-cc-plugins
```

## Skills

Most skills activate when relevant, or run as `/obsidian-kit:<skill>`. The lines below name the exceptions.

- **`audit-tags`** — Audit the vault's tags against the approved taxonomy and apply one approved plan. Runs only when you type it.
- **`bases-pitfalls`** — Known traps of Obsidian Bases. Only Claude loads it, when a view or a query misbehaves.
- **`excali`** — Create or refine an Obsidian Excalidraw drawing in the vault house style.
- **`format-note`** — Write or check Obsidian notes by note-type (map, concept, takeaway, literature, fleeting).
- **`session-wrap-up`** — Reflect on a session and list candidate take-away topics. Runs only when you type it.
- **`session-recommend`** — Pick the one topic to keep. Runs only when you type it.
- **`session-pick-up`** — Turn chosen topics into atomic Zettelkasten cards. Runs only when you type it.
- **`simple-mandarin`** — Write or check controlled Traditional Chinese (Taiwan).

## Obsidian syntax skills

Since 4.0.0, this plugin holds no copy of the official Obsidian skills (Markdown, Bases, CLI). If you want them, install them from their own marketplace:

```bash
claude plugin marketplace add obsidianmd/obsidian-skills
claude plugin install obsidian@obsidian-skills
```

To get their updates without a check of your own, open `/plugin`, go to **Marketplaces**, select `obsidian-skills`, and turn on auto-update. Or run `claude plugin update obsidian@obsidian-skills` when you want.

---

Part of the [21-cc-plugins](https://github.com/21-BreakinCode/cc-plugins) marketplace.
