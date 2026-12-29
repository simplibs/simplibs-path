from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.rules._validations import raise_rule_param_not_callable_error


@pytest.mark.parametrize("value", ["text", None, 5])
def test_raise_rule_param_not_callable_error_contract(subtests: Any, value: object) -> None:
    exc = assert_exception_function(
        subtests,
        raise_rule_param_not_callable_error,
        invalid_params=("NameIs", "rule", value),
        exception_type=ParamError,
        error_name="RULE_PARAM_NOT_CALLABLE_ERROR",
        label="NameIs.rule",
        value=value,
        problem=f"Parameter 'rule' of NameIs() must be a Rule or a callable, got {value!r} of type '{type(value).__name__}'.",
        expected="A Rule instance or a callable taking one value and returning a bool.",
        how_to_fix=f"Pass a Rule (e.g. StartsWith('test_')) or a function as 'rule'.",
        exception=(SimplibsPathError, TypeError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, TypeError)
