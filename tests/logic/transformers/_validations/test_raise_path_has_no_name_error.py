from pathlib import Path
from typing import Any

import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function

from simplibs.path import SimplibsPathError
from simplibs.path.logic.transformers._validations import raise_path_has_no_name_error


@pytest.mark.parametrize("path", [Path(""), Path(".."), Path("/")])
def test_raise_path_has_no_name_error_contract(subtests: Any, path: Path) -> None:
    exc = assert_exception_function(
        subtests,
        raise_path_has_no_name_error,
        invalid_params=(path,),
        exception_type=ParamError,
        error_name="PATH_HAS_NO_NAME_ERROR",
        label=f"path '{path}'",
        value=str(path),
        problem=(
            f"Path '{path}' has no final name component.",
            "It is empty, the current directory ('.'), '..', or a filesystem root.",
        ),
        expected="A path ending with a file or directory name, e.g. 'dir/report.txt'.",
        how_to_fix=(
            "Provide a path that ends with a file or directory name.",
            "Normalize the path with `normalize_path` first if it is '.' or '..'.",
        ),
        exception=(SimplibsPathError, ValueError),
        verbose=False,
    )

    assert isinstance(exc, SimplibsPathError)
    assert isinstance(exc, ValueError)
