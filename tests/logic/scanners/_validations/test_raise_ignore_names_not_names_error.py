from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.scanners._validations import raise_ignore_names_not_names_error


@pytest.mark.parametrize("value", ["build", ".git", ""])
def test_raise_ignore_names_not_names_error_contract(subtests: Any, value: object) -> None:
    exc = assert_exception_function(
        subtests,
        raise_ignore_names_not_names_error,
        invalid_params=(value,),
        exception_type=ParamError,
        error_name="IGNORE_NAMES_NOT_A_COLLECTION_ERROR",
        label="ignore_names",
        value=value,
        problem=(
            f"A single string {value!r} was passed instead of a collection of names.",
            "A string is iterable, so it would be silently split into single characters.",
        ),
        expected="A collection of entry names, e.g. a tuple, list, set or frozenset of strings.",
        how_to_fix=(
            f"Wrap the name in a collection: ignore_names=({value!r},).",
            "Extend the defaults with a union: DEFAULT_IGNORE_NAMES | {'my_dir'}.",
        ),
        exception=(SimplibsPathError, TypeError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, TypeError)
