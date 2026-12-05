"""Where the canonical files and the model registry live for this install.

`agent-team` is installed as a tool (`uv tool install`) and run from the target repository, so
its own `canonical/` and `routing/registry.yaml` cannot be found relative to the working
directory. The wheel carries a copy under the package; a source checkout uses the repository's.
"""

import tomllib
from importlib.resources import files
from pathlib import Path

CANONICAL_DIRNAME = "canonical"
REGISTRY_RELATIVE = Path("routing") / "registry.yaml"


def _source_checkout() -> Path | None:
    """The repository root when agent_team runs from its own source tree (editable install, tests).

    The directories above an installed package belong to whoever installed it, so finding
    `canonical/` and a registry there is not enough: the package must sit at `src/agent_team` under
    a `pyproject.toml` that names this project."""
    package = Path(__file__).resolve().parent
    root = package.parents[1]
    if package != root / "src" / "agent_team":
        return None
    try:
        project = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8")).get("project")
    except (OSError, ValueError):
        return None
    if not isinstance(project, dict) or project.get("name") != "agent-team":
        return None
    return root if (root / CANONICAL_DIRNAME).is_dir() and (root / REGISTRY_RELATIVE).is_file() else None


def bundled_root() -> Path | None:
    """The copy packed into the wheel under `agent_team/_bundled/`, when this is a built install."""
    try:
        bundled = Path(str(files("agent_team").joinpath("_bundled")))
    except (ModuleNotFoundError, TypeError):
        return None
    return bundled if (bundled / CANONICAL_DIRNAME).is_dir() else None


def default_canonical_dir() -> Path:
    """The install's own copy. Never looked up in the working directory, which is usually the target
    repository: its files must not choose the agents, policies or sandbox. A local `canonical/` is
    used only when passed as `--canonical`. A built install carries a bundled copy and always uses it."""
    bundled = bundled_root()
    if bundled is not None:
        return bundled / CANONICAL_DIRNAME
    checkout = _source_checkout()
    if checkout is not None:
        return checkout / CANONICAL_DIRNAME
    # Missing from a broken install; the caller's validation names this path.
    return Path(__file__).resolve().parent / "_bundled" / CANONICAL_DIRNAME


def default_tasks_dir() -> Path | None:
    """The source checkout's eval tasks, or None: a task file carries agent prompts and shell commands,
    so the working directory never chooses them, and the wheel ships none."""
    checkout = _source_checkout()
    return None if checkout is None else checkout / "evals" / "tasks"


def default_registry_for(canonical_dir: Path) -> Path:
    return canonical_dir.parent / REGISTRY_RELATIVE
