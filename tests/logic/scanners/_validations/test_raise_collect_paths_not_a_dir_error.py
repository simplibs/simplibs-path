from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import StateError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.scanners._validations import raise_collect_paths_not_a_dir_error


@pytest.mark.parametrize("path", [Path("some/root"), Path("root")])
def test_raise_collect_paths_not_a_dir_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_collect_paths_not_a_dir_error,
        invalid_params=(path,),
        exception_type=StateError,
        error_name="COLLECT_PATHS_NOT_A_DIRECTORY_ERROR",
        label=f"root directory '{path}'",
        value=str(path),
        problem=(
            f"Cannot collect paths from '{path}'.",
            "Expected a root directory, but an existing regular file was found at this location.",
        ),
        expected="A path pointing to an existing directory that can be scanned.",
        how_to_fix=(
            "Provide a path to a directory instead of a regular file.",
            f"Check if '{path}' was mistakenly passed instead of its parent directory.",
        ),
        exception=(SimplibsPathError, NotADirectoryError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, NotADirectoryError)
