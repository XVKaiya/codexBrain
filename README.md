# Codex Brain

This vault is a compact technical lexicon and working memory for coding tasks.

## How to use

- Start at `00 - Home.md`
- Use `01 - Languages.md` through `13 - Reference Library.md` for readable indexes
- Use `07 - Distros and OpSec.md`, `09 - Security and Privacy.md`, and `10 - Infrastructure.md` for systems and defensive security notes
- Use `tools/brain_browser.py` for terminal browsing and search
- Keep durable knowledge in `knowledge/`
- Keep workflows and checklists in `playbooks/`
- Keep templates in `templates/`
- Keep reusable code shapes in `snippets/`

## Conventions

- Prefer short, factual notes
- Link related notes with Obsidian wikilinks
- Capture decisions, patterns, and failure modes
- Avoid project-specific noise unless it generalizes
- Put commands and examples close to the concept they explain
- Keep notes useful under pressure: debugging, review, implementation
- Tag every durable note with at least one `group/...` tag
- Prefer serious lexicon entries over jokes, aliases, or temporary context

## Terminal browser

Interactive:

```bash
python3 tools/brain_browser.py
```

Noninteractive examples:

```bash
python3 tools/brain_browser.py --list --mode keyword --query "password hash"
python3 tools/brain_browser.py --list --mode topic --query "kubernetes"
python3 tools/brain_browser.py --list --mode category --query "security"
```
