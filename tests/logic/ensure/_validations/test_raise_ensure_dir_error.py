from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import AccessError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.ensure._validations import raise_ensure_dir_error


CAUSE = PermissionError("refused")


@pytest.mark.parametrize("path", [Path("restricted/dir"), Path("dir")])
def test_raise_ensure_dir_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_ensure_dir_error,
        invalid_params=(path, CAUSE),
        exception_type=AccessError,
        error_name="DIRECTORY_CREATION_FAILED_ERROR",
        label=f"directory '{path}'",
        value=str(path),
        problem=(
            f"Failed to guarantee directory at '{path}'.",
            f"OS reported: {CAUSE}",
        ),
        expected="A writable parent filesystem location where directory can be created.",
        how_to_fix=(
            f"Check write permissions for parent directory '{path.parent}'.",
            "Verify that the storage device is mounted and has sufficient free space.",
        ),
        exception=(SimplibsPathError, CAUSE),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, type(CAUSE))
    assert exc.__cause__ is CAUSE
