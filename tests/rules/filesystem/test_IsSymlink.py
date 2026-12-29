from typing import Any
from pathlib import Path
from simplibs.exception import ValidationError
from simplibs.exception.testing import assert_exception_function, Kwargs
from simplibs.rules.testing import assert_rule_contract
from simplibs.path import SimplibsPathError
from simplibs.path.rules import IsSymlink


def test_is_symlink_contract(subtests: Any, tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x")
    missing = tmp_path / "missing"
    link = tmp_path / "link"
    try:
        link.symlink_to(file)
        links = [link, str(link)]
    except (OSError, NotImplementedError):
        links = []  # symlinks are not permitted here — only the negative half is tested
    assert_rule_contract(
        subtests,
        rule=IsSymlink(),
        valid_values=[*links],
        invalid_values=[file, tmp_path, missing, "", "   ", "a\0b", None, 5, b"x", []],
        expected_error_name="IS_SYMLINK_ERROR",
        expected_description="symbolic link",
        verbose=False,
    )


def test_is_symlink_card_for_a_usable_path_that_fails(subtests: Any, tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x")
    missing = tmp_path / "missing"
    link = tmp_path / "link"
    try:
        link.symlink_to(file)
        links = [link, str(link)]
    except (OSError, NotImplementedError):
        links = []  # symlinks are not permitted here — only the negative half is tested
    bad = file
    assert_exception_function(
        subtests,
        func=IsSymlink().validate,
        invalid_params=(bad, Kwargs(value_name="source", context="step")),
        exception_type=ValidationError,
        error_name="IS_SYMLINK_ERROR",
        label="source",
        context="step",
        value=bad,
        expected="a symbolic link",
        problem=f"Path {bad!r} is not a symbolic link.",
        how_to_fix="Provide a path to a symbolic link.",
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )


def test_is_symlink_card_for_a_non_path(subtests: Any) -> None:
    assert_exception_function(
        subtests,
        func=IsSymlink().validate,
        invalid_params=(5, Kwargs(value_name="source")),
        exception_type=ValidationError,
        error_name="IS_SYMLINK_ERROR",
        label="source",
        value=5,
        expected="a symbolic link",
        problem="Value 5 of type 'int' is not a string or Path.",
        how_to_fix="Provide a path as a str or a Path object.",
        exception=(SimplibsPathError, TypeError),
        verbose=False,
    )


def test_is_symlink_card_for_a_blank_string(subtests: Any) -> None:
    assert_exception_function(
        subtests,
        func=IsSymlink().validate,
        invalid_params=("",),
        exception_type=ValidationError,
        error_name="IS_SYMLINK_ERROR",
        value="",
        problem="Value '' cannot be used as a path (it is blank or contains a null byte).",
        how_to_fix="Provide a non-blank path without null bytes.",
        exception=(SimplibsPathError, ValueError),
        expected='a symbolic link',
        verbose=False,
    )
