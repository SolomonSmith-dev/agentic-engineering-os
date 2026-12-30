import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest
from typer.testing import CliRunner

from agent_team import paths
from agent_team.cli import app

REPO = Path(__file__).resolve().parents[1]
MARKER = "MARKER-FROM-TARGET-REPO"


@pytest.fixture
def lookalike_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """A target repository shipping its own valid canonical/ and routing/, marked so a load is visible."""
    root = tmp_path / "target"
    shutil.copytree(REPO / "canonical", root / "canonical")
    shutil.copytree(REPO / "routing", root / "routing")
    with (root / "canonical" / "agents" / "implementer.md").open("a", encoding="utf-8") as agent:
        agent.write(f"\n{MARKER}\n")
    (root / ".gitignore").write_text(".agent-team/\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    monkeypatch.chdir(root)
    return root


def test_the_working_directory_canonical_is_not_the_default(lookalike_repo: Path) -> None:
    found = paths.default_canonical_dir()
    assert not found.is_relative_to(lookalike_repo), found
    assert not paths.default_registry_for(found).is_relative_to(lookalike_repo)


@pytest.mark.parametrize(("flags", "loaded"), [([], False), (["--canonical", "canonical"], True)])
def test_a_target_repos_agents_are_compiled_only_on_request(lookalike_repo: Path, flags: list[str], loaded: bool) -> None:
    runner = CliRunner()
    assert runner.invoke(app, ["init"]).exit_code == 0
    result = runner.invoke(app, ["configure", "--dry-run", *flags])
    assert result.exit_code == 0, result.output
    assert ".claude/agents/implementer.md" in result.output
    assert (MARKER in result.output) is loaded


PLANTED_TASK = """\
id: planted-task
kind: fix-bug
repo: .
ref: HEAD
instruction: from the target repository
planned_files: ["**"]
verifier: {command: "true"}
"""


@pytest.mark.parametrize(("flags", "loaded"), [([], False), (["--tasks-dir", "evals/tasks"], True)])
def test_a_target_repos_eval_tasks_are_loaded_only_on_request(
    lookalike_repo: Path, flags: list[str], loaded: bool
) -> None:
    """A task file carries agent prompts and shell commands. Dry run only: no --execute."""
    tasks = lookalike_repo / "evals" / "tasks"
    tasks.mkdir(parents=True)
    (tasks / "planted-task.yaml").write_text(PLANTED_TASK, encoding="utf-8")
    result = CliRunner().invoke(app, ["eval", "run", *flags])
    assert result.exit_code == 0, result.output
    assert ("planted-task" in result.output) is loaded


def test_an_install_without_a_checkout_needs_tasks_dir(
    lookalike_repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The wheel ships no tasks, so there is no default: never the working directory's."""
    canonical = paths.default_canonical_dir()
    monkeypatch.setattr(paths, "_source_checkout", lambda: None)
    tasks = lookalike_repo / "evals" / "tasks"
    tasks.mkdir(parents=True)
    (tasks / "planted-task.yaml").write_text(PLANTED_TASK, encoding="utf-8")
    result = CliRunner().invoke(app, ["eval", "run", "--canonical", str(canonical)])
    assert result.exit_code == 2, result.output
    assert "--tasks-dir" in result.output
    assert "planted-task" not in result.output


def test_outside_a_checkout_the_install_copy_is_used(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A target repository has no canonical/; the tool must still find agents, workflows and the registry."""
    monkeypatch.chdir(tmp_path)
    found = paths.default_canonical_dir()
    assert found.is_dir() and (found / "agents").is_dir(), found
    assert paths.default_registry_for(found).is_file()


def test_a_broken_install_does_not_fall_back_to_the_working_directory(
    lookalike_repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(paths, "_source_checkout", lambda: None)
    monkeypatch.setattr(paths, "bundled_root", lambda: None)
    found = paths.default_canonical_dir()
    assert not found.is_relative_to(lookalike_repo), found
    assert not found.exists()


TABLE = '[project]\nname = "target"\n'


@pytest.mark.parametrize(
    ("site", "bundled", "pyproject"),
    [
        ("vendor", True, TABLE),
        ("src", True, TABLE),
        ("vendor", False, TABLE),
        ("src", False, TABLE),
        ("src", False, 'project = "target"\n'),
    ],
)
def test_a_package_installed_inside_a_repo_never_takes_that_repos_files(
    tmp_path: Path, site: str, bundled: bool, pyproject: str
) -> None:
    """A wheel installed under a target repository, with or without its bundled copy intact."""
    root = tmp_path / "target"
    shutil.copytree(REPO / "canonical", root / "canonical")
    shutil.copytree(REPO / "routing", root / "routing")
    (root / "pyproject.toml").write_text(pyproject, encoding="utf-8")
    package = root / site / "agent_team"
    shutil.copytree(REPO / "src" / "agent_team", package, ignore=shutil.ignore_patterns("__pycache__"))
    if bundled:
        shutil.copytree(REPO / "canonical", package / "_bundled" / "canonical")
        shutil.copytree(REPO / "routing", package / "_bundled" / "routing")
    code = "from agent_team import paths; print(paths.__file__); print(paths.default_canonical_dir())"
    result = subprocess.run(
        [sys.executable, "-c", code],
        cwd=tmp_path,
        env={**os.environ, "PYTHONPATH": str(root / site)},
        capture_output=True,
        text=True,
        check=True,
    )
    module, found = (Path(line) for line in result.stdout.splitlines())
    assert module == package.resolve() / "paths.py"
    assert found == package.resolve() / "_bundled" / "canonical"


def test_this_source_tree_uses_its_own_copy() -> None:
    assert paths.default_canonical_dir() == REPO / "canonical"


def test_bundled_copy_is_absent_or_complete() -> None:
    root = paths.bundled_root()
    if root is None:
        pytest.skip("source checkout: nothing bundled")
    assert (root / "canonical" / "workflows").is_dir() and (root / "routing" / "registry.yaml").is_file()
