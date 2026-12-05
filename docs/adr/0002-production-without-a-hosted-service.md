---
status: proposed
---

# "In production" means a tagged install on a clean machine, not a hosted service

`agent-team` is a CLI that runs repository code and holds a person's GitHub credential, so hosting it for strangers would mean running untrusted code with our own money and accounts. For 1.0.0, production means that a tag installs on a clean machine and completes a first run from the production runbook alone, and that CI rehearses this. The URL that works without cloning is a recorded run page: static, read-only, with no agent behind it. We reject a hosted run service, and publishing to PyPI stays out (a tag install is already locked).

This is a proxy answer that the owner has not confirmed.
