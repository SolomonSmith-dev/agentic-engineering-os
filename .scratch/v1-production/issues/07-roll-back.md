# 07: Roll back to the previous tag without losing the run record

**Label:** ready-for-agent
**Parent:** #65
**Blocked by:** None (can start immediately).

## What to build

A newer agent-team migrates the run record forward, and an older one refuses a newer record. Give the owner a safe way back: install the previous tag and still have a working record.

## Acceptance criteria

- [ ] Before a migration changes an existing run record, a copy of the old one is kept in the state directory
- [ ] The refusal message names the copy or the step to take
- [ ] A test upgrades a record, restores the copy and opens it with the old schema version
- [ ] The steps are written where the runbook can link to them
- [ ] No run record is deleted
