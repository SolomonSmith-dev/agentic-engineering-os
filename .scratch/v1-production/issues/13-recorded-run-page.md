# 13: Recorded run page: see a real run without cloning

**Label:** needs-triage (rests on a proxy guess: spec question Q4)
**Parent:** #65
**Blocked by:** 10, 11.

## What to build

A static, read-only page with one real recorded run and the eval results. Turning on GitHub Pages and publishing are the owner's steps.

## Acceptance criteria

- [ ] The page shows the states, cost, diff, review verdict and a link to the draft pull request
- [ ] It shows the eval table
- [ ] It is built from the run record and eval results by a repeatable command
- [ ] Redaction is applied, and the owner reads the page before it is public
- [ ] No local paths, secrets or private repository names appear
- [ ] No server and no agent sits behind it
