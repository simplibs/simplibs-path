from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.transformers._validations import raise_path_not_within_root_error


@pytest.mark.parametrize(("path", "root"), [(Path("other/a.py"), Path("src")), (Path("src-old/a"), Path("src"))])
def test_raise_path_not_within_root_error_contract(subtests: Any, path: Path, root: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_path_not_within_root_error,
        invalid_params=(path, root),
        exception_type=ParamError,
        error_name="PATH_NOT_WITHIN_ROOT_ERROR",
        label=f"path '{path}'",
        value=str(path),
        problem=(
            f"Path '{path}' is not located inside the root directory '{root}'.",
            "The path cannot be expressed relative to this root.",
        ),
        expected=f"A path located inside '{root}'.",
        how_to_fix=(
            f"Provide a path that starts with '{root}'.",
            "Check that both paths are absolute, or both are relative to the same base.",
            "Normalize both paths with `normalize_path` before comparing them.",
        ),
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, ValueError)
