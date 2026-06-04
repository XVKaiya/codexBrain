---
tags:
  - group/tools
  - tool/git
---

# Git

## Core ideas

- Commit history should tell a story
- Small commits are easier to review and revert
- Never rewrite shared history without coordination

## Useful commands

- `git status`
- `git diff`
- `git log --oneline --decorate --graph --all`
- `git show <commit>`
- `git blame <file>`
- `git branch --all`

## Practical habits

- Check `git status` before editing
- Review staged changes before committing
- Use `git diff --check` to catch whitespace mistakes

## Risk notes

- `git reset --hard` is destructive
- `git clean -fd` deletes untracked files
- `git checkout -- <file>` discards local changes
