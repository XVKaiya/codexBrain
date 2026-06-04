---
tags:
  - group/tools
  - tooling
category: tools
topics:
  - vault browser
  - search
  - ncurses
---

# Brain Browser

`brain_browser.py` is a terminal browser for this Obsidian vault.

It renders a small useful subset of Markdown in the note view:

- `**bold**` is displayed as bold text.
- `*italic*` and `_italic_` are displayed as italic text, or underlined when the terminal lacks italic support.
- `` `inline code` `` and fenced code blocks are dimmed.
- `[[Obsidian Links]]`, `[[target|labels]]`, and `[markdown links](target)` are rendered as selectable links when they point to notes in the vault.
- Notes with incoming links get a `Backlinks` section at the bottom; each backlink is selectable and opens the source note.

## Run

```bash
python3 tools/brain_browser.py
```

## Noninteractive search

```bash
python3 tools/brain_browser.py --list --mode keyword --query "hash password"
python3 tools/brain_browser.py --list --mode topic --query "kubernetes"
python3 tools/brain_browser.py --list --mode category --query "security"
python3 tools/brain_browser.py --list --mode tag --query "lang/python"
```

## Keys

- `/`: search in the current mode.
- `m`: cycle search mode.
- `t`: topic search.
- `c`: category search.
- `r`: reset.
- `enter`: open note.
- `tab`: select next link inside an open note.
- `enter`: open the selected link inside an open note.
- `mouse click`: open a visible link when the terminal supports curses mouse events.
- `b`: go back from an open note or return to the list.
- `esc`: return from an open note to the list.
- `j/k` or arrow keys: move.
- `q`: quit.
