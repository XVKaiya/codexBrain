---
tags:
  - group/tools
  - tool/shell
---

# Shell

## Core ideas

- Prefer composable commands
- Quote variables unless you explicitly want splitting
- Treat command output as data when possible

## Common patterns

- Use `rg` for search
- Use `find` for filesystem traversal
- Use `sed -n '1,120p' <file>` for small reads
- Use `jq` for JSON when available

## Safety rules

- Check commands before running destructive operations
- Prefer dry runs when the tool supports them
- Be careful with globbing and redirection

## Debugging shell issues

- Print variables with `printf '%q\n' "$var"`
- Inspect exit codes with `echo $?`
- Reduce the command until the failure is isolated
