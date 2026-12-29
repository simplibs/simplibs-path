from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.rules._validations import raise_rule_param_not_bool_error


@pytest.mark.parametrize("value", [1, "yes", None])
def test_raise_rule_param_not_bool_error_contract(subtests: Any, value: object) -> None:
    exc = assert_exception_function(
        subtests,
        raise_rule_param_not_bool_error,
        invalid_params=("IsHidden", "check_attributes", value),
        exception_type=ParamError,
        error_name="RULE_PARAM_NOT_BOOL_ERROR",
        label="IsHidden.check_attributes",
        value=value,
        problem=f"Parameter 'check_attributes' of IsHidden() must be a bool, got {value!r} of type '{type(value).__name__}'.",
        expected="True or False.",
        how_to_fix=f"Pass True or False as 'check_attributes'.",
        exception=(SimplibsPathError, TypeError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, TypeError)
