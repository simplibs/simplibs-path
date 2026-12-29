from typing import Any, NoReturn
from simplibs.exception import AccessError
# Outers
from ....exceptions import SimplibsPathError


def raise_normalize_path_error(
    path: Any,
    caught_exc: Exception,
) -> NoReturn:
    """Raise AccessError when path normalization or resolution fails.

    Raises:
        AccessError: Always.
    """

    # 1. Raise structured AccessError wrapping the caught resolution exception instance
    raise AccessError(
        error_name="PATH_NORMALIZATION_FAILED_ERROR",
        label=f"path '{path}'",
        value=str(path),
        problem=(
            f"Could not resolve or normalize path '{path}'.",
            f"OS reported: {caught_exc}",
        ),
        expected="A valid path string or Path instance that can be resolved on this system.",
        how_to_fix=(
            "Check for recursive or circular symlinks on the path.",
            "Ensure the path contains no null bytes or characters invalid for the operating system.",
            "Ensure the path format is valid for the operating system.",
        ),
        exception=(SimplibsPathError, caught_exc),
    )


_DESIGN_NOTES = """
# raise_normalize_path_error — normalize_path Failure Diagnostic

## Purpose
Single point of failure for "the path could not be resolved". Raised from
`normalize_path` for OS-level errors, symlink loops (`RuntimeError` before
Python 3.13, `OSError` after) and invalid path text such as an embedded null
byte (`ValueError`).

## The Caught Error Is Kept
It is passed to `exception=`, so it stays the `__cause__` and its class stays
catchable.
"""