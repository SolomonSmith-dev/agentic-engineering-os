# 09: CI rehearses a clean-machine install and first run

**Label:** needs-triage (rests on a proxy guess: spec question Q3)
**Parent:** #65
**Blocked by:** 08.

## What to build

On a runner that has not checked out the project into its working directory, install a given ref as a tool and take a small sample repository from `doctor` to the end of a bug-fix run, with the fake worker and the real sandbox.

## Acceptance criteria

- [ ] The tool is installed from the ref, not run from a clone
- [ ] `doctor`, `init`, `configure`, `inspect`, `run` and `trace` all run against the sample repository
- [ ] The bundled canonical files are the ones used
- [ ] No model call, no key and no real pull request
- [ ] A broken install or a failed step fails the job
- [ ] The job runs on pull requests, on Linux
