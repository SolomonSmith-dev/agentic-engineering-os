---
status: proposed
---

# agent-team 1.0.0 ships as a standalone CLI, not as another system's engine

The design of 2026-10-31 (`docs/superpowers/specs/2026-10-31-numenor-engine-design.md`) made this repository the run engine that Numenor calls. Numenor has since been archived, so we will ship 1.0.0 as a CLI a person runs on their own machine, with dogfood as the version gate (`docs/ARCHITECTURE.md`, locked sub-decisions). The Numenor interface, which is task-file input, path locks and the ports from other repositories, is not a 1.0.0 gate. Goals that stand on their own, such as a whole-run budget halt, can still be in 1.0.0. The unmerged engine branches stay as they are.

This is a proxy answer that the owner has not confirmed.
