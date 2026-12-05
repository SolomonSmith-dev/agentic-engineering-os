# 03: Clear the open dependency alerts: bump first, justify the rest

**Label:** needs-triage (rests on a proxy guess: spec question Q6)
**Parent:** #65
**Blocked by:** None (can start immediately).

## What to build

The 13 open alerts (1 high) are all on one package that comes in through the optional eval baseline group. Bump it, or write down why it cannot move.

## Acceptance criteria

- [ ] Each alert is closed by a bump or has a written reason in the security document
- [ ] The default install still has the same three runtime dependencies
- [ ] The eval dry run still works with the baseline group installed
- [ ] CI passes
