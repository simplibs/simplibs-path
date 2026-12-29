from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import StateError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.ensure._validations import raise_ensure_file_not_a_file_error


@pytest.mark.parametrize("path", [Path("some/dir"), Path("dir")])
def test_raise_ensure_file_not_a_file_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_ensure_file_not_a_file_error,
        invalid_params=(path,),
        exception_type=StateError,
        error_name="PATH_IS_NOT_A_FILE_ERROR",
        label=f"path '{path}'",
        value=str(path),
        problem=f"Expected file at '{path}', but an existing directory was found at this location.",
        expected="A regular file path or a non-existent path where a file can be created.",
        how_to_fix=(
            "Provide a path pointing to a file rather than a directory.",
            f"Remove or rename the existing directory at '{path}' if a file is intended.",
        ),
        exception=(SimplibsPathError, IsADirectoryError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, IsADirectoryError)
