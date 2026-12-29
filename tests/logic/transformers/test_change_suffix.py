from typing import Any
from pathlib import Path
import pytest
from simplibs.exception import ParamError, ValidationError
from simplibs.path.logic.transformers import change_suffix


@pytest.mark.parametrize(
    "path, new_suffix, expected",
    [
        ("dir/report.txt", ".md", "dir/report.md"),
        ("dir/report", ".md", "dir/report.md"),
        ("dir/report.txt", "", "dir/report"),
        ("archive.tar.gz", ".zip", "archive.tar.zip"),
        (".bashrc", ".bak", ".bashrc.bak"),
        ("dir/report.txt", ".tar.gz", "dir/report.tar.gz"),
        ("dir/report.TXT", ".md", "dir/report.md"),
    ],
)
def test_change_suffix_replaces_adds_or_removes(path: Any, new_suffix: Any, expected: Any) -> None:
    assert change_suffix(path, new_suffix) == Path(expected)


def test_change_suffix_accepts_path_instances() -> None:
    assert change_suffix(Path("a/b.txt"), ".md") == Path("a/b.md")


def test_change_suffix_does_not_touch_the_disk_or_expand_user() -> None:
    assert change_suffix("~/notes.txt", ".md") == Path("~/notes.md")


@pytest.mark.parametrize("bad_suffix", ["txt", ".", "/etc", ".a/b", ".a\\b", ".a\0b"])
def test_change_suffix_rejects_malformed_suffix(bad_suffix: Any) -> None:
    with pytest.raises(ParamError) as caught:
        change_suffix("dir/report.txt", bad_suffix)
    assert caught.value.error_name == "INVALID_PATH_SUFFIX_ERROR"


@pytest.mark.parametrize("nameless", [".", ".."])
def test_change_suffix_rejects_nameless_paths(nameless: Any) -> None:
    with pytest.raises(ParamError) as caught:
        change_suffix(nameless, ".txt")
    assert caught.value.error_name == "PATH_HAS_NO_NAME_ERROR"


def test_change_suffix_rejects_a_filesystem_root() -> None:
    with pytest.raises(ParamError) as caught:
        change_suffix(Path.cwd().anchor, ".txt")
    assert caught.value.error_name == "PATH_HAS_NO_NAME_ERROR"


@pytest.mark.parametrize("value", ["", "  ", None, 5])
def test_change_suffix_rejects_invalid_path_input(value: Any) -> None:
    with pytest.raises(ValidationError):
        change_suffix(value, ".txt")


def test_change_suffix_rejects_non_string_suffix() -> None:
    with pytest.raises(ValidationError):
        change_suffix("a.txt", 5)
