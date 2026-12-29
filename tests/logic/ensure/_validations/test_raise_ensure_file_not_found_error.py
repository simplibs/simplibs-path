from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import NotFoundError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.ensure._validations import raise_ensure_file_not_found_error


@pytest.mark.parametrize("path", [Path("missing/a.txt"), Path("a.txt")])
def test_raise_ensure_file_not_found_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_ensure_file_not_found_error,
        invalid_params=(path,),
        exception_type=NotFoundError,
        error_name="FILE_NOT_FOUND_ERROR",
        label=f"file '{path}'",
        value=str(path),
        problem=(
            f"Required file '{path}' does not exist on disk.",
            "Automatic creation was disabled because `create=False` was passed.",
        ),
        expected="An existing file path, or call ensure_file with create=True.",
        how_to_fix=(
            f"Ensure the file exists at '{path}' before invoking ensure_file.",
            "Set `create=True` if you want ensure_file to create missing files automatically.",
        ),
        exception=(SimplibsPathError, FileNotFoundError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, FileNotFoundError)
