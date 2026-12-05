"""Where the canonical files and the model registry live for this install.

`agent-team` is installed as a tool (`uv tool install`) and run from the target repository, so
its own `canonical/` and `routing/registry.yaml` cannot be found relative to the working
directory. The wheel carries a copy under the package; a source checkout uses the repository's.
"""

from importlib.resources import files
from pathlib import Path

CANONICAL_DIRNAME = "canonical"
REGISTRY_RELATIVE = Path("routing") / "registry.yaml"


def _source_checkout() -> Path | None:
    """The repository root when agent_team runs from its own source tree (editable install, tests)."""
    root = Path(__file__).resolve().parents[2]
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
    used only when passed as `--canonical`."""
    for root in (_source_checkout(), bundled_root()):
        if root is not None:
            return root / CANONICAL_DIRNAME
    # Missing from a broken install; the caller's validation names this path.
    return Path(__file__).resolve().parent / "_bundled" / CANONICAL_DIRNAME


def default_registry_for(canonical_dir: Path) -> Path:
    return canonical_dir.parent / REGISTRY_RELATIVE
