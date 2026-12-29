from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.rules._validations import raise_has_suffix_no_suffixes_error


def test_raise_has_suffix_no_suffixes_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_has_suffix_no_suffixes_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="HAS_SUFFIX_NO_SUFFIXES_ERROR",
        label="HasSuffix.suffixes",
        value=(),
        problem=(
            "HasSuffix() was created without any suffix.",
            "A rule without a suffix to look for could never accept or reject anything.",
        ),
        expected="At least one suffix, e.g. HasSuffix('.py') or HasSuffix('.md', '.rst').",
        how_to_fix="Pass one or more suffixes: HasSuffix('.py').",
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, ValueError)
