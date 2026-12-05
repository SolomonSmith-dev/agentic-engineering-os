import shutil
import subprocess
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


def test_bundled_copy_is_absent_or_complete() -> None:
    root = paths.bundled_root()
    if root is None:
        pytest.skip("source checkout: nothing bundled")
    assert (root / "canonical" / "workflows").is_dir() and (root / "routing" / "registry.yaml").is_file()
