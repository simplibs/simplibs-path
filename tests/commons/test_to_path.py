from typing import Any
from pathlib import Path
import pytest
from simplibs.path.commons import to_path


@pytest.mark.parametrize(
    "value, expected",
    [
        ("dir/file.txt", Path("dir/file.txt")),
        (Path("dir/file.txt"), Path("dir/file.txt")),
        (".", Path(".")),
        ("~", Path.home()),
    ],
)
def test_to_path_converts_valid_candidates(value: Any, expected: Any) -> None:
    assert to_path(value) == expected


@pytest.mark.parametrize(
    "value",
    [None, 42, 1.5, b"file.txt", ["a"], "", "   ", "\t\n", "a\0b", Path("a\0b")],
)
def test_to_path_returns_none_for_non_paths(value: Any) -> None:
    assert to_path(value) is None


def test_to_path_never_raises_for_unknown_user() -> None:
    result = to_path("~no_such_user_for_sure_123")
    assert result is None or isinstance(result, Path)


def test_to_path_does_not_resolve_or_touch_the_disk() -> None:
    value = "definitely/not/existing/../here"
    assert to_path(value) == Path(value)


@pytest.mark.parametrize("error", [RuntimeError, OSError, ValueError])
def test_to_path_returns_none_when_the_expansion_fails(monkeypatch: pytest.MonkeyPatch, error: type[Exception]) -> None:
    def refuse(self):
        raise error("cannot expand")

    monkeypatch.setattr(Path, "expanduser", refuse)
    assert to_path("~somebody") is None
