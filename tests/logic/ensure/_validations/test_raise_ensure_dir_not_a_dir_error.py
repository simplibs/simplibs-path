from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import StateError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.ensure._validations import raise_ensure_dir_not_a_dir_error


@pytest.mark.parametrize("path", [Path("some/file"), Path("file")])
def test_raise_ensure_dir_not_a_dir_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_ensure_dir_not_a_dir_error,
        invalid_params=(path,),
        exception_type=StateError,
        error_name="PATH_IS_NOT_A_DIRECTORY_ERROR",
        label=f"path '{path}'",
        value=str(path),
        problem=f"Expected directory at '{path}', but an existing file was found at this location.",
        expected="A directory path or a non-existent path where a directory can be created.",
        how_to_fix=(
            "Provide a path to a directory or a location that does not yet exist.",
            f"Remove or rename the existing file at '{path}' if it should be replaced by a directory.",
        ),
        exception=(SimplibsPathError, NotADirectoryError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, NotADirectoryError)
