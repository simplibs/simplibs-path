from typing import Any
import os
from pathlib import Path
import pytest
from simplibs.exception import ParamError, ValidationError
from simplibs.path.logic.transformers import rebase_path


def test_rebase_path_maps_between_roots(tmp_path: Path) -> None:
    result = rebase_path(
        tmp_path / "src" / "pkg" / "a.py",
        source_root=tmp_path / "src",
        target_root=tmp_path / "out",
    )
    assert result == (tmp_path / "out" / "pkg" / "a.py").resolve()


def test_rebase_path_root_itself_maps_to_target_root(tmp_path: Path) -> None:
    result = rebase_path(tmp_path / "src", source_root=tmp_path / "src", target_root=tmp_path / "out")
    assert result == (tmp_path / "out").resolve()


def test_rebase_path_can_change_suffix(tmp_path: Path) -> None:
    result = rebase_path(
        tmp_path / "src" / "a.py",
        source_root=tmp_path / "src",
        target_root=tmp_path / "out",
        new_suffix=".md",
    )
    assert result == (tmp_path / "out" / "a.md").resolve()


def test_rebase_path_empty_suffix_removes_extension(tmp_path: Path) -> None:
    kept = rebase_path(tmp_path / "s" / "a.py", source_root=tmp_path / "s", target_root=tmp_path / "t")
    removed = rebase_path(
        tmp_path / "s" / "a.py", source_root=tmp_path / "s", target_root=tmp_path / "t", new_suffix=""
    )
    assert kept.name == "a.py"
    assert removed.name == "a"


def test_rebase_path_creates_nothing_on_disk(tmp_path: Path) -> None:
    rebase_path(tmp_path / "s" / "a.py", source_root=tmp_path / "s", target_root=tmp_path / "t")
    assert not (tmp_path / "t").exists()


def test_rebase_path_works_with_relative_inputs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)
    result = rebase_path("src/a.py", source_root="src", target_root="out")
    assert result == (tmp_path / "out" / "a.py").resolve()


def test_rebase_path_rejects_path_outside_source_root(tmp_path: Path) -> None:
    with pytest.raises(ParamError) as caught:
        rebase_path(tmp_path / "elsewhere" / "a.py", source_root=tmp_path / "src", target_root=tmp_path / "out")
    assert caught.value.error_name == "PATH_NOT_WITHIN_ROOT_ERROR"


@pytest.mark.parametrize("bad_suffix", ["md", ".", "/x"])
def test_rebase_path_rejects_malformed_suffix(tmp_path: Path, bad_suffix: Any) -> None:
    with pytest.raises(ParamError) as caught:
        rebase_path(
            tmp_path / "s" / "a.py",
            source_root=tmp_path / "s",
            target_root=tmp_path / "t",
            new_suffix=bad_suffix,
        )
    assert caught.value.error_name == "INVALID_PATH_SUFFIX_ERROR"


def test_rebase_path_rejects_invalid_arguments(tmp_path: Path) -> None:
    with pytest.raises(ValidationError):
        rebase_path("", source_root=tmp_path, target_root=tmp_path)
    with pytest.raises(ValidationError):
        rebase_path(tmp_path, source_root="", target_root=tmp_path)
    with pytest.raises(ValidationError):
        rebase_path(tmp_path, source_root=tmp_path, target_root=tmp_path, new_suffix=5)


@pytest.mark.skipif(os.name == "nt", reason="Needs symlinks")
def test_rebase_path_keeps_the_name_of_a_link(tmp_path: Path) -> None:
    (tmp_path / "src").mkdir()
    (tmp_path / "outside.py").write_text("")
    (tmp_path / "src" / "link.py").symlink_to(tmp_path / "outside.py")
    result = rebase_path(tmp_path / "src" / "link.py", source_root=tmp_path / "src", target_root=tmp_path / "out")
    assert result == tmp_path.resolve() / "out" / "link.py"
