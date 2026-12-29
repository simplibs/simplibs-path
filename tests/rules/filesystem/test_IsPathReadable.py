from typing import Any
from pathlib import Path
from simplibs.exception import ValidationError
from simplibs.exception.testing import assert_exception_function, Kwargs
from simplibs.rules.testing import assert_rule_contract
from simplibs.path import SimplibsPathError
from simplibs.path.rules import IsPathReadable


def test_is_path_readable_contract(subtests: Any, tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x")
    missing = tmp_path / "missing"
    assert_rule_contract(
        subtests,
        rule=IsPathReadable(),
        valid_values=[file, str(file), tmp_path],
        invalid_values=[missing, str(missing), "", "   ", "a\0b", None, 5, b"x", []],
        expected_error_name="IS_PATH_READABLE_ERROR",
        expected_description="readable path",
        verbose=False,
    )


def test_is_path_readable_card_for_a_usable_path_that_fails(subtests: Any, tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x")
    missing = tmp_path / "missing"
    bad = missing
    assert_exception_function(
        subtests,
        func=IsPathReadable().validate,
        invalid_params=(bad, Kwargs(value_name="source", context="step")),
        exception_type=ValidationError,
        error_name="IS_PATH_READABLE_ERROR",
        label="source",
        context="step",
        value=bad,
        expected="a readable file or directory",
        problem=f"Path {bad!r} is not readable (it is missing, not a regular file or directory, or access is denied).",
        how_to_fix="Provide a path to a file or directory you have permission to read.",
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )


def test_is_path_readable_card_for_a_non_path(subtests: Any) -> None:
    assert_exception_function(
        subtests,
        func=IsPathReadable().validate,
        invalid_params=(5, Kwargs(value_name="source")),
        exception_type=ValidationError,
        error_name="IS_PATH_READABLE_ERROR",
        label="source",
        value=5,
        expected="a readable file or directory",
        problem="Value 5 of type 'int' is not a string or Path.",
        how_to_fix="Provide a path as a str or a Path object.",
        exception=(SimplibsPathError, TypeError),
        verbose=False,
    )


def test_is_path_readable_card_for_a_blank_string(subtests: Any) -> None:
    assert_exception_function(
        subtests,
        func=IsPathReadable().validate,
        invalid_params=("",),
        exception_type=ValidationError,
        error_name="IS_PATH_READABLE_ERROR",
        value="",
        problem="Value '' cannot be used as a path (it is blank or contains a null byte).",
        how_to_fix="Provide a non-blank path without null bytes.",
        exception=(SimplibsPathError, ValueError),
        expected='a readable file or directory',
        verbose=False,
    )
