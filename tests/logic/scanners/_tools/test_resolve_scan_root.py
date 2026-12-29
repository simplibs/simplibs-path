from types import SimpleNamespace
from pathlib import Path
import sys
from simplibs.exception import AccessError
import os
import pytest
from simplibs.exception import AccessError, NotFoundError, StateError
from simplibs.path.logic.scanners._tools import resolve_scan_root


def test_resolve_scan_root_returns_the_normalized_directory(tmp_path: Path) -> None:
    assert resolve_scan_root(tmp_path) == tmp_path.resolve()


def test_resolve_scan_root_normalizes_a_relative_root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (tmp_path / "sub").mkdir()
    monkeypatch.chdir(tmp_path)
    result = resolve_scan_root("sub/../sub")
    assert result.is_absolute()
    assert result == (tmp_path / "sub").resolve()


def test_resolve_scan_root_accepts_a_string(tmp_path: Path) -> None:
    assert resolve_scan_root(str(tmp_path)) == tmp_path.resolve()


def test_resolve_scan_root_rejects_a_missing_root(tmp_path: Path) -> None:
    with pytest.raises(NotFoundError) as caught:
        resolve_scan_root(tmp_path / "missing")
    assert caught.value.error_name == "COLLECT_PATHS_ROOT_NOT_FOUND_ERROR"


def test_resolve_scan_root_rejects_a_file(tmp_path: Path) -> None:
    target = tmp_path / "a.txt"
    target.write_text("x")
    with pytest.raises(StateError) as caught:
        resolve_scan_root(target)
    assert caught.value.error_name == "COLLECT_PATHS_NOT_A_DIRECTORY_ERROR"


@pytest.mark.skipif(os.name == "nt" or (hasattr(os, "geteuid") and os.geteuid() == 0), reason="Needs POSIX permissions and a non-root user")
def test_resolve_scan_root_rejects_an_unreadable_root(tmp_path: Path) -> None:
    locked = tmp_path / "locked"
    locked.mkdir()
    locked.chmod(0o000)
    try:
        with pytest.raises(AccessError) as caught:
            resolve_scan_root(locked)
        assert caught.value.error_name == "COLLECT_PATHS_ROOT_UNREADABLE_ERROR"
    finally:
        locked.chmod(0o755)


def test_resolve_scan_root_reports_a_refused_look_as_an_access_error(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(path):
        raise PermissionError("refused")

    monkeypatch.setattr(sys.modules["simplibs.path.logic.scanners._tools.resolve_scan_root"], "stat_or_none", refuse)
    with pytest.raises(AccessError) as caught:
        resolve_scan_root(tmp_path)
    assert caught.value.error_name == "COLLECT_PATHS_ROOT_UNREADABLE_ERROR"


def test_resolve_scan_root_reports_a_refused_listing_as_an_access_error(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(path):
        raise PermissionError("refused")

    module = sys.modules["simplibs.path.logic.scanners._tools.resolve_scan_root"]
    monkeypatch.setattr(module, "os", SimpleNamespace(scandir=refuse))
    with pytest.raises(AccessError) as caught:
        resolve_scan_root(tmp_path)
    assert caught.value.error_name == "COLLECT_PATHS_ROOT_UNREADABLE_ERROR"
