from typing import Any
import errno
import sys
from pathlib import Path
from types import SimpleNamespace
import pytest

from simplibs.exception import AccessError
from simplibs.path import ensure_file, is_within, normalize_path
from simplibs.path.logic._commons import resolve_path


@pytest.fixture
def loop(tmp_path):
    first, second = tmp_path / "first", tmp_path / "second"
    try:
        first.symlink_to(second)
        second.symlink_to(first)
    except (OSError, NotImplementedError):
        pytest.skip("Creating symlinks is not permitted here.")
    return first


def test_a_missing_path_resolves(tmp_path: Path) -> None:
    assert resolve_path(tmp_path / "nowhere") == (tmp_path / "nowhere").resolve()


@pytest.mark.parametrize("call", [normalize_path, ensure_file])
def test_a_symlink_loop_is_an_access_error(loop: Any, call: Any) -> None:
    with pytest.raises(AccessError) as caught:
        call(loop)
    assert caught.value.error_name == "PATH_NORMALIZATION_FAILED_ERROR"


def test_a_looping_path_is_within_nothing(loop: Any, tmp_path: Path) -> None:
    assert is_within(loop, tmp_path) is False


def test_resolve_path_raises_for_a_loop_found_after_resolving(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def loop(path, *args, **kwargs):
        raise OSError(errno.ELOOP, "loop")

    module = sys.modules["simplibs.path.logic._commons.resolve_path"]
    monkeypatch.setattr(Path, "resolve", lambda self, strict=False: self)
    monkeypatch.setattr(module, "os", SimpleNamespace(stat=loop))
    with pytest.raises(OSError):
        resolve_path(tmp_path)
