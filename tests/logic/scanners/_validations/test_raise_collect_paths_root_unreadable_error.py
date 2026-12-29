from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import AccessError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.scanners._validations import raise_collect_paths_root_unreadable_error


CAUSE = PermissionError("refused")


@pytest.mark.parametrize("path", [Path("some/root"), Path("root")])
def test_raise_collect_paths_root_unreadable_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_collect_paths_root_unreadable_error,
        invalid_params=(path, CAUSE),
        exception_type=AccessError,
        error_name="COLLECT_PATHS_ROOT_UNREADABLE_ERROR",
        label=f"root directory '{path}'",
        value=str(path),
        problem=(
            f"Cannot list the entries of '{path}'.",
            f"OS reported: {CAUSE}",
        ),
        expected="A root directory the current user is allowed to read.",
        how_to_fix=(
            f"Check read and execute permissions of '{path}'.",
            "Scan a directory you have access to, or run with sufficient permissions.",
        ),
        exception=(SimplibsPathError, CAUSE),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, type(CAUSE))
    assert exc.__cause__ is CAUSE
