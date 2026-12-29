from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import AccessError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.ensure._validations import raise_ensure_file_create_error


CAUSE = PermissionError("refused")


@pytest.mark.parametrize("path", [Path("restricted/a.txt"), Path("a.txt")])
def test_raise_ensure_file_create_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_ensure_file_create_error,
        invalid_params=(path, CAUSE),
        exception_type=AccessError,
        error_name="FILE_CREATION_FAILED_ERROR",
        label=f"file '{path}'",
        value=str(path),
        problem=(
            f"Failed to create file at '{path}'.",
            f"OS reported: {CAUSE}",
        ),
        expected="A writable directory location where a new file can be created.",
        how_to_fix=(
            f"Check write permissions for directory '{path.parent}'.",
            "Verify that the storage device is accessible and not read-only.",
        ),
        exception=(SimplibsPathError, CAUSE),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, type(CAUSE))
    assert exc.__cause__ is CAUSE
