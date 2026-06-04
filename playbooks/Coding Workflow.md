---
tags:
  - group/workflows
  - workflow/coding
---

# Coding Workflow

## Default loop

1. Read the relevant files
2. Find the smallest surface area that needs to change
3. Make the change
4. Run the narrowest useful verification
5. Expand verification if risk remains

## Before editing

- Check the current state of the worktree
- Search for existing patterns
- Identify tests or scripts that cover the behavior

## During editing

- Prefer local, minimal edits
- Keep naming consistent with the codebase
- Preserve unrelated user changes

## After editing

- Review the diff
- Run focused tests or linting
- Summarize any remaining risk clearly
