# 11: Dogfood on ARDA and one personal repository

**Label:** ready-for-human (the owner starts the stack and judges the pull requests)
**Parent:** #65
**Blocked by:** 06, 10.

## What to build

The version gate for 1.0.0: real bug-fix runs judged against the written stand-in pass bar.

## Acceptance criteria

- [ ] Up to three open ARDA issues, each pinned by a failing test on main first
- [ ] At least two of three draft pull requests are ones a person would merge without edits
- [ ] No write outside the worktree, no reviewer transcript leak, under $3 per run in `trace`
- [ ] One run on one more personal repository
- [ ] No repository that someone else owns is used
- [ ] The result is recorded in the architecture document
