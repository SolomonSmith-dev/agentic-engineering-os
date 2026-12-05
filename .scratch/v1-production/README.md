# v1.0.0 tickets: drafts, not on GitHub yet

Spec: https://github.com/SolomonSmith-dev/agentic-engineering-os/issues/65

A guard blocked the command that creates these issues, so they are drafts. When the owner allows it, file each one as a sub-issue of #65 in number order, with its label and blocked-by links, then delete this folder.

| # | Ticket | Label | Blocked by |
|---|---|---|---|
| 01 | Owner security review and required checks | ready-for-human | none |
| 02 | Whole-run budget stop | needs-triage | none |
| 03 | Clear the dependency alerts | needs-triage | none |
| 04 | CI: macOS by hand, no hard-coded version | ready-for-agent | none |
| 05 | True README and bootstrap guide, CHANGELOG | ready-for-agent | none |
| 06 | trace --follow | ready-for-agent | none |
| 07 | Roll back without losing the run record | ready-for-agent | none |
| 08 | Path to production | needs-triage | none |
| 09 | Clean-machine rehearsal in CI | needs-triage | 08 |
| 10 | Paid eval run and README numbers | ready-for-human | none |
| 11 | Dogfood on ARDA and one personal repository | ready-for-human | 06, 10 |
| 12 | Production runbook | needs-triage | 02, 07, 08 |
| 13 | Recorded run page | needs-triage | 10, 11 |
| 14 | Release 1.0.0 | ready-for-human | all others, #19, #53 |

Existing issues to reuse, as sub-issues of #65:

- #19, label `ready-for-agent`, blocked by 10 (`docs/ARCHITECTURE.md:379`). Add a comment: the `ensure_run_branch` item is done, the PR step calls it.
- #53, label `ready-for-agent`, blocked by 11, since the GIF needs a real run.
