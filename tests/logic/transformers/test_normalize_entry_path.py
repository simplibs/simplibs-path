from typing import Any
import os
from pathlib import Path

import pytest

from simplibs.exception import AccessError, ParamError, ValidationError
from simplibs.path.logic.transformers import normalize_entry_path


def _symlink_or_skip(link: Path, target: Path) -> None:
    """Create a symlink, or skip the test where that is not permitted."""
    try:
        link.symlink_to(target, target_is_directory=target.is_dir())
    except (OSError, NotImplementedError):
        pytest.skip("Creating symlinks is not permitted here.")


def test_normalize_entry_path_returns_absolute_path(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    result = normalize_entry_path("some/dir")

    assert result.is_absolute()
    assert result == (tmp_path / "some" / "dir").resolve()


def test_normalize_entry_path_does_not_require_existence(tmp_path: Path) -> None:
    target = tmp_path / "missing" / "deep" / "file.txt"

    assert normalize_entry_path(target) == target


def test_normalize_entry_path_collapses_parent_references(tmp_path: Path) -> None:
    messy = tmp_path / "a" / ".." / "b" / "." / "file.txt"

    assert normalize_entry_path(messy) == tmp_path / "b" / "file.txt"


def test_normalize_entry_path_expands_user() -> None:
    assert normalize_entry_path("~") == Path.home().resolve()
    assert normalize_entry_path("~/file.txt") == Path.home().resolve() / "file.txt"


def test_normalize_entry_path_accepts_path_instances(tmp_path: Path) -> None:
    target = tmp_path / "file.txt"

    assert normalize_entry_path(target) == target


def test_normalize_entry_path_is_idempotent(tmp_path: Path) -> None:
    once = normalize_entry_path(tmp_path / "folder" / ".." / "file.txt")

    assert normalize_entry_path(once) == once


@pytest.mark.parametrize("value", ["", "   ", None, 42, b"x"])
def test_normalize_entry_path_rejects_invalid_input(value: Any) -> None:
    with pytest.raises(ValidationError):
        normalize_entry_path(value)


def test_normalize_entry_path_rejects_filesystem_root(tmp_path: Path) -> None:
    with pytest.raises(ParamError) as caught:
        normalize_entry_path(tmp_path.anchor)
    assert caught.value.error_name == "PATH_HAS_NO_NAME_ERROR"


def test_normalize_entry_path_reports_null_byte() -> None:
    with pytest.raises(AccessError) as caught:
        normalize_entry_path("bad\0path")
    assert caught.value.error_name == "PATH_NORMALIZATION_FAILED_ERROR"


def test_normalize_entry_path_resolves_symlinked_parent(tmp_path: Path) -> None:
    real = tmp_path / "real"
    real.mkdir()

    link = tmp_path / "link"
    _symlink_or_skip(link, real)

    result = normalize_entry_path(link / "file.txt")

    assert result == real / "file.txt"
    assert "link" not in result.parts


def test_normalize_entry_path_preserves_final_symlink(tmp_path: Path) -> None:
    target = tmp_path / "target.txt"
    target.write_text("content")

    link = tmp_path / "link.txt"
    _symlink_or_skip(link, target)

    result = normalize_entry_path(link)

    assert result == link
    assert result.is_symlink()
    assert result.resolve() == target.resolve()


def test_normalize_entry_path_preserves_dangling_symlink(tmp_path: Path) -> None:
    link = tmp_path / "dangling.txt"
    _symlink_or_skip(link, tmp_path / "missing.txt")

    result = normalize_entry_path(link)

    assert result == link
    assert result.is_symlink()
    assert not result.exists()


def test_normalize_entry_path_preserves_final_name_through_parent_symlink(
    tmp_path: Path,
) -> None:
    real = tmp_path / "real"
    real.mkdir()

    link = tmp_path / "link"
    _symlink_or_skip(link, real)

    target = link / "entry.txt"
    result = normalize_entry_path(target)

    assert result == real / "entry.txt"
    assert result.name == "entry.txt"


def test_normalize_entry_path_lexical_parent_collapses_before_resolution(
    tmp_path: Path,
) -> None:
    real = tmp_path / "real"
    real.mkdir()

    link = tmp_path / "link"
    _symlink_or_skip(link, real)

    target = link / ".." / "link" / "entry.txt"
    result = normalize_entry_path(target)

    assert result == real / "entry.txt"


def test_normalize_entry_path_keeps_final_name_case(tmp_path: Path) -> None:
    target = tmp_path / "MiXeD_Name.TXT"

    assert normalize_entry_path(target).name == "MiXeD_Name.TXT"


def test_normalize_entry_path_does_not_follow_final_symlink_by_default(
    tmp_path: Path,
) -> None:
    target = tmp_path / "target"
    target.mkdir()

    link = tmp_path / "link"
    _symlink_or_skip(link, target)

    result = normalize_entry_path(link)

    assert result == link
    assert result.is_symlink()


def test_normalize_entry_path_resolves_real_parent_for_missing_entry(
    tmp_path: Path,
) -> None:
    real = tmp_path / "real"
    real.mkdir()

    link = tmp_path / "link"
    _symlink_or_skip(link, real)

    result = normalize_entry_path(link / "missing.txt")

    assert result == real / "missing.txt"
    assert not result.exists()


def test_normalize_entry_path_preserves_entry_name_after_parent_resolution(
    tmp_path: Path,
) -> None:
    real = tmp_path / "real"
    real.mkdir()

    link = tmp_path / "link"
    _symlink_or_skip(link, real)

    entry_name = "entry.txt"
    result = normalize_entry_path(link / entry_name)

    assert result.name == entry_name
    assert result.parent == real


@pytest.mark.skipif(os.name == "nt", reason="Needs symlinks")
def test_normalize_entry_path_resolves_dots_behind_a_link_like_the_system(tmp_path: Path) -> None:
    (tmp_path / "other" / "sub").mkdir(parents=True)
    (tmp_path / "link").symlink_to(tmp_path / "other" / "sub")
    assert normalize_entry_path(f"{tmp_path}/link/../x") == tmp_path.resolve() / "other" / "x"


@pytest.mark.parametrize("ending", ["a/..", "."])
def test_normalize_entry_path_names_a_folder_written_with_dots(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, ending: Any) -> None:
    monkeypatch.chdir(tmp_path)
    assert normalize_entry_path(ending) == tmp_path.resolve()


def test_normalize_entry_path_expands_a_bare_tilde() -> None:
    assert normalize_entry_path("~") == Path.home().parent.resolve() / Path.home().name
