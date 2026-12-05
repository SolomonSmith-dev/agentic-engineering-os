# 08: Path to production: clean-machine target, env var names, health check

**Label:** needs-triage (rests on a proxy guess: spec question Q3)
**Parent:** #65
**Blocked by:** None (can start immediately).

## What to build

State where agent-team runs in production and give one command that fails when a run cannot work there. Today `doctor` always exits 0.

## Acceptance criteria

- [ ] The deploy target is written down: supported hosts and what must be installed
- [ ] Environment variables are listed by name only, with purpose: `ANTHROPIC_API_KEY`, `CLAUDE_CODE_OAUTH_TOKEN`, `GH_TOKEN`, `GITHUB_TOKEN`, `CODEX_API_KEY` (Codex runtime only)
- [ ] The health check exits non-zero when git, claude, srt or model auth is missing, and says which
- [ ] A missing GitHub login is reported, since no draft pull request can open without it
- [ ] No value of any variable is printed
- [ ] Tests cover a healthy host and each failure
