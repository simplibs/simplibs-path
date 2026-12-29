from pathlib import Path
import pytest

from simplibs.path.logic._commons import stat_or_none


def test_an_existing_path_gives_its_stat(tmp_path: Path) -> None:
    assert stat_or_none(tmp_path) is not None


def test_a_missing_path_gives_none(tmp_path: Path) -> None:
    assert stat_or_none(tmp_path / "nowhere") is None


def test_a_refusal_of_the_system_is_not_reported_as_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(path, *args, **kwargs):
        raise PermissionError("refused")

    monkeypatch.setattr("os.stat", refuse)
    with pytest.raises(PermissionError):
        stat_or_none(tmp_path)
