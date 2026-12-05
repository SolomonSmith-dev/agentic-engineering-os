# 12: Production runbook

**Label:** needs-triage (rests on a proxy guess: spec question Q3)
**Parent:** #65
**Blocked by:** 02, 07, 08.

## What to build

One document that lets a person who is not the author deploy, roll back, monitor and handle trouble.

## Acceptance criteria

- [ ] Deploy: install a named tag, set up, health check, first run
- [ ] Roll back: previous tag, including the run record steps
- [ ] Monitor: following a run, reading the run record, watching spend
- [ ] On-call steps: stuck lock, sandbox failure, budget halt, expired login, leaked key, bad draft pull request, stale worktrees
- [ ] Every command in it has been run once on a clean machine
- [ ] Environment variables appear by name only
