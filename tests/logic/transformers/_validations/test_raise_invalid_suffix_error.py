from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.transformers._validations import raise_invalid_suffix_error


@pytest.mark.parametrize("suffix", ["txt", ".", "./a"])
def test_raise_invalid_suffix_error_contract(subtests: Any, suffix: object) -> None:
    exc = assert_exception_function(
        subtests,
        raise_invalid_suffix_error,
        invalid_params=(suffix,),
        exception_type=ParamError,
        error_name="INVALID_PATH_SUFFIX_ERROR",
        label="new_suffix",
        value=suffix,
        problem=(
            f"Suffix {suffix!r} is not a valid file suffix.",
            "A suffix must be empty, or start with a dot followed by at least one character, without any path separator.",
        ),
        expected="An empty string (removes the suffix) or a string such as '.txt'.",
        how_to_fix=(
            "Start the suffix with a dot, e.g. '.txt' instead of 'txt'.",
            "Remove path separators ('/' or '\\\\') from the suffix.",
            "Use an empty string if the suffix should be removed.",
        ),
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, ValueError)
