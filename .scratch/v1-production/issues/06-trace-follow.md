# 06: Follow a run as it happens with trace --follow

**Label:** ready-for-agent
**Parent:** #65
**Blocked by:** None (can start immediately).

## What to build

The owner watches a run's states, cost and tool calls while it runs. The architecture document says this lands before dogfood.

## Acceptance criteria

- [ ] `trace` can follow one run and prints new transitions as they are recorded
- [ ] It exits when the run ends
- [ ] It only reads the run record
- [ ] It works while another process holds the run
- [ ] A test covers a run that changes during the follow
