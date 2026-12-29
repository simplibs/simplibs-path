from pathlib import Path
import pytest
from simplibs.path.logic.ensure._tools import find_blocking_file


def test_finds_the_file_above_the_path(tmp_path: Path) -> None:
    (tmp_path / "f").write_text("")
    assert find_blocking_file(tmp_path / "f" / "a" / "b") == tmp_path / "f"


def test_finds_the_path_itself(tmp_path: Path) -> None:
    (tmp_path / "f").write_text("")
    assert find_blocking_file(tmp_path / "f") == tmp_path / "f"


def test_returns_none_when_directories_lead_there(tmp_path: Path) -> None:
    assert find_blocking_file(tmp_path / "missing" / "deeper") is None


def test_returns_none_when_nothing_can_be_seen(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("os.path.lexists", lambda path: False)
    assert find_blocking_file(tmp_path) is None
