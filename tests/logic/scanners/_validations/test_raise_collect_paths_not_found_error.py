from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import NotFoundError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.scanners._validations import raise_collect_paths_not_found_error


@pytest.mark.parametrize("path", [Path("some/root"), Path("root")])
def test_raise_collect_paths_not_found_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_collect_paths_not_found_error,
        invalid_params=(path,),
        exception_type=NotFoundError,
        error_name="COLLECT_PATHS_ROOT_NOT_FOUND_ERROR",
        label=f"root directory '{path}'",
        value=str(path),
        problem=(
            f"Cannot scan directory tree at '{path}'.",
            "The specified root directory does not exist on disk.",
        ),
        expected="An existing directory path to use as the root for path collection.",
        how_to_fix=(
            f"Verify that the path '{path}' exists before collecting paths from it.",
            "Ensure parent directories are correctly spelled and accessible.",
        ),
        exception=(SimplibsPathError, FileNotFoundError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, FileNotFoundError)
