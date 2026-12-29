from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.rules._validations import raise_has_suffix_invalid_suffix_error


@pytest.mark.parametrize("suffix", ["py", ".", "a/b", None, 5])
def test_raise_has_suffix_invalid_suffix_error_contract(subtests: Any, suffix: object) -> None:
    exc = assert_exception_function(
        subtests,
        raise_has_suffix_invalid_suffix_error,
        invalid_params=(suffix,),
        exception_type=ParamError,
        error_name="HAS_SUFFIX_INVALID_SUFFIX_ERROR",
        label="HasSuffix.suffixes",
        value=suffix,
        problem=(
            f"{suffix!r} is not a valid file suffix.",
            "A suffix must be an empty string (no suffix) or a string such as '.txt', without any path separator.",
        ),
        expected="Strings such as '.py', '.tar.gz', or '' for a name without a suffix.",
        how_to_fix=(
            "Start each suffix with a dot, e.g. '.py' instead of 'py'.",
            "Remove path separators from the suffix.",
        ),
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, ValueError)
