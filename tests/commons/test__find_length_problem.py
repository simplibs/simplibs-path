from typing import Any
import pytest
from simplibs.path.commons._find_length_problem import _find_length_problem


@pytest.mark.parametrize("windows, posix", [(True, True), (True, False), (False, True)])
def test_find_length_problem_accepts_255_ascii(windows: Any, posix: Any) -> None:
    assert _find_length_problem("a" * 255, windows=windows, posix=posix) is None


@pytest.mark.parametrize("windows, posix", [(True, True), (True, False), (False, True)])
def test_find_length_problem_rejects_256_ascii(windows: Any, posix: Any) -> None:
    assert _find_length_problem("a" * 256, windows=windows, posix=posix) is not None


def test_find_length_problem_counts_bytes_on_posix() -> None:
    name = "é" * 128
    assert _find_length_problem(name, windows=False, posix=True) is not None
    assert _find_length_problem(name, windows=True, posix=False) is None


def test_find_length_problem_counts_utf16_units_on_windows() -> None:
    name = "😀" * 128
    assert _find_length_problem(name, windows=True, posix=False) is not None
    assert _find_length_problem("😀" * 127, windows=True, posix=False) is None


def test_find_length_problem_with_no_platform_selected_accepts_anything() -> None:
    assert _find_length_problem("a" * 1000, windows=False, posix=False) is None


def test_find_length_problem_does_not_raise_on_lone_surrogates() -> None:
    assert _find_length_problem("a\udc80b", windows=True, posix=True) is None
