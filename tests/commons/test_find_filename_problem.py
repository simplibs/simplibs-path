import sys
from types import SimpleNamespace
from typing import Any
import os
import pytest
from simplibs.path.commons import find_filename_problem


@pytest.mark.parametrize(
    "name",
    ["report.txt", "my file (1).txt", ".bashrc", "archive.tar.gz", "ěščř.txt", "a" * 255, "x", "CONSOLE.txt"],
)
def test_find_filename_problem_accepts_valid_names(name: Any) -> None:
    assert find_filename_problem(name) is None


@pytest.mark.parametrize(
    "name, fragment",
    [
        ("", "empty"),
        ("   ", "empty"),
        (".", "reserved directory"),
        ("..", "reserved directory"),
        ("a/b", "separator"),
        ("a\0b", "null byte"),
        ("a\\b", "separator"),
        ("a:b", "forbids"),
        ("a?b", "forbids"),
        ("a*b", "forbids"),
        ('a"b', "forbids"),
        ("a<b", "forbids"),
        ("a>b", "forbids"),
        ("a|b", "forbids"),
        ("a\x01b", "control character"),
        ("name.", "dot or a space"),
        ("name ", "dot or a space"),
        ("con", "reserved Windows"),
        ("CON.txt", "reserved Windows"),
        ("nul.log", "reserved Windows"),
        ("Com1", "reserved Windows"),
        ("lpt9.txt", "reserved Windows"),
        ("a" * 256, "longer"),
        ("é" * 128, "longer"),
    ],
)
def test_find_filename_problem_reports_the_reason(name: Any, fragment: Any) -> None:
    problem = find_filename_problem(name)
    assert problem is not None
    assert fragment in problem


@pytest.mark.parametrize("name", ["", ".", "..", "a/b", "a\0b"])
def test_find_filename_problem_universal_rules_ignore_portable_flag(name: Any) -> None:
    assert find_filename_problem(name, portable=False) is not None


def test_find_filename_problem_non_portable_accepts_ordinary_names() -> None:
    assert find_filename_problem("report.txt", portable=False) is None


@pytest.mark.skipif(os.name == "nt", reason="POSIX-only behavior")
@pytest.mark.parametrize("name", ["a:b", "con", "name.", "a?b"])
def test_find_filename_problem_non_portable_allows_windows_only_problems_on_posix(name: Any) -> None:
    assert find_filename_problem(name, portable=False) is None


@pytest.mark.skipif(os.name != "nt", reason="Windows-only behavior")
@pytest.mark.parametrize("name", ["a:b", "con", "name.", "a?b"])
def test_find_filename_problem_non_portable_still_rejects_windows_problems_on_windows(name: Any) -> None:
    assert find_filename_problem(name, portable=False) is not None


@pytest.mark.parametrize("name", ["a:b", "con", "name.", "a?b"])
def test_find_filename_problem_non_portable_skips_windows_rules_on_a_faked_posix(monkeypatch: pytest.MonkeyPatch, name: Any) -> None:
    module = sys.modules["simplibs.path.commons.find_filename_problem"]
    monkeypatch.setattr(module, "os", SimpleNamespace(name="posix"))
    assert module.find_filename_problem(name, portable=False) is None
