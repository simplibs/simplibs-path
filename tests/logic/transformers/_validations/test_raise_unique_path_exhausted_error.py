from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import OperationError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.transformers._validations import raise_unique_path_exhausted_error


@pytest.mark.parametrize(("path", "attempts"), [(Path("a.txt"), 1), (Path("dir"), 1000)])
def test_raise_unique_path_exhausted_error_contract(subtests: Any, path: Path, attempts: object) -> None:
    exc = assert_exception_function(
        subtests,
        raise_unique_path_exhausted_error,
        invalid_params=(path, attempts),
        exception_type=OperationError,
        error_name="UNIQUE_PATH_EXHAUSTED_ERROR",
        label=f"path '{path}'",
        value=str(path),
        problem=(
            f"Could not find a free name for '{path}' after {attempts} attempts.",
            "Every numbered candidate already exists.",
        ),
        expected="A path with at least one free numbered variant within the attempt limit.",
        how_to_fix=(
            "Clean up the existing numbered variants of this path.",
            "Use a different base name or target directory.",
            "Raise `max_attempts` if that many variants are really needed.",
        ),
        exception=(SimplibsPathError, FileExistsError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, FileExistsError)
