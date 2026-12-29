from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import AccessError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.transformers._validations import raise_normalize_path_error


CAUSE = OSError("symlink loop")


@pytest.mark.parametrize("path", ["a\0b", "loop/link", Path("loop")])
def test_raise_normalize_path_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_normalize_path_error,
        invalid_params=(path, CAUSE),
        exception_type=AccessError,
        error_name="PATH_NORMALIZATION_FAILED_ERROR",
        label=f"path '{path}'",
        value=str(path),
        problem=(
            f"Could not resolve or normalize path '{path}'.",
            f"OS reported: {CAUSE}",
        ),
        expected="A valid path string or Path instance that can be resolved on this system.",
        how_to_fix=(
            "Check for recursive or circular symlinks on the path.",
            "Ensure the path contains no null bytes or characters invalid for the operating system.",
            "Ensure the path format is valid for the operating system.",
        ),
        exception=(SimplibsPathError, CAUSE),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, type(CAUSE))
    assert exc.__cause__ is CAUSE
