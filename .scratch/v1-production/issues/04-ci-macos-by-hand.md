# 04: CI: run macOS by hand and stop hard-coding the version

**Label:** ready-for-agent
**Parent:** #65
**Blocked by:** None (can start immediately).

## What to build

The workflow comment says macOS is run by hand with `workflow_dispatch`, but there is no such trigger. Add it, so the owner can run macOS before a tag. Linux stays the only job on pull requests.

Open pull request #64 edits the same workflow. Work on top of it if it has merged.

## Acceptance criteria

- [ ] The test workflow can be started by hand and then runs on macOS and Linux
- [ ] Pull requests and pushes still run Linux only
- [ ] The required check name `test (ubuntu-latest)` is unchanged
- [ ] The console script check reads the expected version from the project metadata
- [ ] The ticket itself starts no macOS run (it costs money)
