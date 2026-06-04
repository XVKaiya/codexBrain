---
tags:
  - group/workflows
  - workflow/incident
  - ops
---

# Incident Triage

## First questions

- What is broken?
- Who is affected?
- When did it start?
- What changed recently?

## Stabilize

- Reduce user impact
- Roll back if a recent change is clearly responsible
- Disable risky paths when possible
- Communicate concrete status

## Investigate

- Check logs, metrics, and traces
- Compare healthy and unhealthy paths
- Identify the first failing boundary

## Afterward

- Write a concise root cause
- Add detection
- Add prevention where practical
