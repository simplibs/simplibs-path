from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.scanners._validations import raise_nothing_to_collect_error


def test_raise_nothing_to_collect_error_contract(subtests: Any) -> None:
    exc = assert_exception_function(
        subtests,
        raise_nothing_to_collect_error,
        invalid_params=(),
        exception_type=ParamError,
        error_name="NOTHING_TO_COLLECT_ERROR",
        label="collect_files, collect_dirs",
        value="collect_files=False, collect_dirs=False",
        problem=(
            "Both collect_files and collect_dirs are False.",
            "Nothing could ever be collected, so the scan would be pointless.",
        ),
        expected="At least one of collect_files or collect_dirs set to True.",
        how_to_fix=(
            "Set collect_files=True to collect files.",
            "Set collect_dirs=True to collect directories.",
        ),
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, ValueError)
