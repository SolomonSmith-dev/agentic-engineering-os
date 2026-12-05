# 01: Owner security review and required checks before 1.0.0

**Label:** ready-for-human
**Parent:** #65
**Blocked by:** None (can start immediately).

## What to build

The owner reviews the trust boundaries before the release and decides what `main` must require.

## Acceptance criteria

- [ ] The owner has reviewed the threat model against the current code
- [ ] Anything found is reported and fixed through the private route in the security document, not in this issue
- [ ] The owner has decided whether lint and secret scan become required checks on `main`
- [ ] The owner has merged or closed the open CI and hook pull requests (#58, #64)
