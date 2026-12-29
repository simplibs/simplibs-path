from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import AccessError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.transformers._validations import raise_unique_path_inaccessible_error


CAUSE = PermissionError("refused")


@pytest.mark.parametrize("path", [Path("a"), Path("dir/b.txt")])
def test_raise_unique_path_inaccessible_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_unique_path_inaccessible_error,
        invalid_params=(path, CAUSE),
        exception_type=AccessError,
        error_name="UNIQUE_PATH_INACCESSIBLE_ERROR",
        label="path",
        value=str(path),
        problem=f"It cannot be told whether '{path}' is free: {CAUSE}",
        expected="a name whose availability can be checked",
        how_to_fix=(
            "Shorten the file name if it is too long.",
            "Check the permissions of the parent directory.",
        ),
        exception=(SimplibsPathError, CAUSE),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, type(CAUSE))
    assert exc.__cause__ is CAUSE
