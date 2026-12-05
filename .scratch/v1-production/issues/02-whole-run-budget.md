# 02: Stop a run at a dollar and wall-clock limit for the whole run

**Label:** needs-triage (rests on a proxy guess: spec question Q5)
**Parent:** #65
**Blocked by:** None (can start immediately).

## What to build

The owner sets one limit for a whole workflow run. When spend or time passes it, the run stops, records why and exits 3. Today only each agent call has a cap.

## Acceptance criteria

- [ ] A run takes a whole-run dollar limit and a wall-clock limit
- [ ] A run over either limit stops, records a budget halt in the run record and exits 3
- [ ] A resumed run counts what it already spent
- [ ] No Numenor task file is needed
- [ ] Tests use the fake worker, with no model call
- [ ] The threat model entry for runaway cost is updated
