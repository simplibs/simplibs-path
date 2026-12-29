from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.rules._validations import raise_rule_param_not_path_error


@pytest.mark.parametrize("value", ["", "   ", None, b"src"])
def test_raise_rule_param_not_path_error_contract(subtests: Any, value: object) -> None:
    exc = assert_exception_function(
        subtests,
        raise_rule_param_not_path_error,
        invalid_params=("IsWithin", "root", value),
        exception_type=ParamError,
        error_name="RULE_PARAM_NOT_PATH_ERROR",
        label="IsWithin.root",
        value=value,
        problem=(
            f"Parameter 'root' of IsWithin() must be a non-blank str or a Path "
            f"without a null byte, got {value!r} of type '{type(value).__name__}'."
        ),
        expected="A non-blank string or a Path instance.",
        how_to_fix=f"Pass a directory path as 'root', e.g. Path('src') or 'src'.",
        exception=(SimplibsPathError, TypeError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, TypeError)
