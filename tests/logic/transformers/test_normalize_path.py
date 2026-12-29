from typing import Any
import os
from pathlib import Path
import pytest
from simplibs.exception import AccessError, ValidationError
from simplibs.path.logic.transformers import normalize_path


def _symlink_or_skip(link: Path, target: Path) -> None:
    """Create a directory symlink, or skip the test where that is not permitted."""
    try:
        link.symlink_to(target, target_is_directory=True)
    except (OSError, NotImplementedError):
        pytest.skip("Creating symlinks is not permitted here.")


def test_normalize_path_returns_absolute_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    result = normalize_path("some/dir")
    assert result.is_absolute()
    assert result == (tmp_path / "some" / "dir").resolve()


def test_normalize_path_does_not_require_existence(tmp_path: Path) -> None:
    target = tmp_path / "missing" / "deep" / "file.txt"
    assert normalize_path(target) == target.resolve()


def test_normalize_path_collapses_parent_references(tmp_path: Path) -> None:
    messy = tmp_path / "a" / ".." / "b" / "." / "c"
    assert normalize_path(messy) == (tmp_path / "b" / "c").resolve()


def test_normalize_path_expands_user() -> None:
    assert normalize_path("~") == Path.home().resolve()


def test_normalize_path_accepts_path_instances(tmp_path: Path) -> None:
    assert normalize_path(tmp_path) == tmp_path.resolve()


def test_normalize_path_is_idempotent(tmp_path: Path) -> None:
    once = normalize_path(tmp_path / "x" / "..")
    assert normalize_path(once) == once


@pytest.mark.parametrize("value", ["", "   ", None, 42, b"x"])
def test_normalize_path_rejects_invalid_input(value: Any) -> None:
    with pytest.raises(ValidationError):
        normalize_path(value)


@pytest.mark.parametrize("resolve_symlinks", [True, False])
def test_normalize_path_reports_null_byte(resolve_symlinks: Any) -> None:
    with pytest.raises(AccessError) as caught:
        normalize_path("bad\0path", resolve_symlinks=resolve_symlinks)
    assert caught.value.error_name == "PATH_NORMALIZATION_FAILED_ERROR"


def test_normalize_path_follows_symlinks_by_default(tmp_path: Path) -> None:
    real = tmp_path / "real"
    real.mkdir()
    link = tmp_path / "link"
    _symlink_or_skip(link, real)
    assert normalize_path(link / "file.txt") == (real / "file.txt").resolve()


def test_normalize_path_can_keep_symlinks(tmp_path: Path) -> None:
    real = tmp_path / "real"
    real.mkdir()
    link = tmp_path / "link"
    _symlink_or_skip(link, real)
    result = normalize_path(link / "file.txt", resolve_symlinks=False)
    assert result == Path(os.path.abspath(link / "file.txt"))
    assert "link" in result.parts


def test_normalize_path_lexical_mode_collapses_parent_references(tmp_path: Path) -> None:
    messy = tmp_path / "a" / ".." / "b"
    assert normalize_path(messy, resolve_symlinks=False) == Path(os.path.abspath(tmp_path / "b"))
