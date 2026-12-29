from pathlib import Path
import pytest

from simplibs.exception import AccessError
from simplibs.path import make_unique_path
from simplibs.path.logic.transformers._tools import is_name_taken


def test_a_free_and_a_taken_name(tmp_path: Path) -> None:
    assert is_name_taken(tmp_path / "a") is False
    (tmp_path / "a").touch()
    assert is_name_taken(tmp_path / "a") is True


def test_a_name_that_cannot_be_looked_at_is_not_reported_as_free(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(path, *args, **kwargs):
        raise PermissionError("refused")

    monkeypatch.setattr("os.lstat", refuse)
    with pytest.raises(AccessError) as caught:
        make_unique_path(tmp_path / "a")
    assert caught.value.error_name == "UNIQUE_PATH_INACCESSIBLE_ERROR"
