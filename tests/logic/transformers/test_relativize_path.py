from typing import Any
import sys
import os
from pathlib import Path
import pytest
from simplibs.exception import ParamError, ValidationError
from simplibs.path.logic.transformers import relativize_path


def test_relativize_path_returns_part_below_root(tmp_path: Path) -> None:
    assert relativize_path(tmp_path / "src" / "a.py", root=tmp_path) == Path("src/a.py")


def test_relativize_path_same_path_is_dot(tmp_path: Path) -> None:
    assert relativize_path(tmp_path, root=tmp_path) == Path(".")


def test_relativize_path_normalizes_both_sides(tmp_path: Path) -> None:
    messy_path = tmp_path / "x" / ".." / "src" / "a.py"
    messy_root = tmp_path / "y" / ".."
    assert relativize_path(messy_path, root=messy_root) == Path("src/a.py")


def test_relativize_path_works_for_missing_paths(tmp_path: Path) -> None:
    assert relativize_path(tmp_path / "no" / "such", root=tmp_path / "no") == Path("such")


def test_relativize_path_rejects_path_outside_root(tmp_path: Path) -> None:
    with pytest.raises(ParamError) as caught:
        relativize_path(tmp_path / "other" / "a.py", root=tmp_path / "src")
    assert caught.value.error_name == "PATH_NOT_WITHIN_ROOT_ERROR"


def test_relativize_path_sibling_with_common_prefix_is_outside(tmp_path: Path) -> None:
    with pytest.raises(ParamError) as caught:
        relativize_path(tmp_path / "src2" / "a.py", root=tmp_path / "src")
    assert caught.value.error_name == "PATH_NOT_WITHIN_ROOT_ERROR"


@pytest.mark.parametrize("value", ["", None, 3])
def test_relativize_path_rejects_invalid_input(tmp_path: Path, value: Any) -> None:
    with pytest.raises(ValidationError):
        relativize_path(value, root=tmp_path)
    with pytest.raises(ValidationError):
        relativize_path(tmp_path, root=value)


@pytest.mark.skipif(os.name == "nt", reason="Needs symlinks")
@pytest.mark.parametrize("target", ["src/a.py", "outside.py"])
def test_relativize_path_keeps_the_name_of_a_link(tmp_path: Path, target: Any) -> None:
    (tmp_path / "src").mkdir()
    (tmp_path / target).write_text("")
    (tmp_path / "src" / "link.py").symlink_to(tmp_path / target)
    assert relativize_path(tmp_path / "src" / "link.py", root=tmp_path / "src") == Path("link.py")


@pytest.mark.skipif(os.name == "nt", reason="Needs symlinks")
def test_relativize_path_knows_a_link_to_the_root_as_the_root(tmp_path: Path) -> None:
    (tmp_path / "src").mkdir()
    (tmp_path / "alias").symlink_to(tmp_path / "src")
    assert relativize_path(tmp_path / "alias", root=tmp_path / "src") == Path(".")


def test_relativize_path_resolves_a_path_ending_in_dots(tmp_path: Path) -> None:
    assert relativize_path(tmp_path / "a" / "b" / "..", root=tmp_path) == Path("a")


def test_relativize_path_knows_another_spelling_of_the_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    module = sys.modules["simplibs.path.logic.transformers.relativize_path"]
    monkeypatch.setattr(module, "normalize_entry_path", lambda path: tmp_path.parent / "elsewhere")
    assert relativize_path(tmp_path, root=tmp_path) == Path(".")
