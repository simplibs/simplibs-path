from pathlib import Path
from typing import NoReturn
from simplibs.exception import AccessError
# Outers
from ....exceptions import SimplibsPathError


def raise_unique_path_inaccessible_error(
    path: Path,
    caught_exc: OSError,
) -> NoReturn:
    """Raise the error for a name whose availability the OS refuses to tell.

    Args:
        path: The candidate path.
        caught_exc: The error of the operating system.

    Raises:
        AccessError: Always.
    """

    # 1. Raise the card
    raise AccessError(
        error_name="UNIQUE_PATH_INACCESSIBLE_ERROR",
        label="path",
        value=str(path),
        expected="a name whose availability can be checked",
        problem=f"It cannot be told whether '{path}' is free: {caught_exc}",
        how_to_fix=("Shorten the file name if it is too long.", "Check the permissions of the parent directory."),
        exception=(SimplibsPathError, caught_exc),
    )


_DESIGN_NOTES = """
# raise_unique_path_inaccessible_error

## Purpose
Raised by `make_unique_path` when the OS refuses to look at a candidate.
"""
