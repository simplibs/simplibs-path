from pathlib import Path
from typing import NoReturn
from simplibs.exception import NotFoundError
# Outers
from ....exceptions import SimplibsPathError


def raise_collect_paths_not_found_error(path: Path) -> NoReturn:
    """Raise NotFoundError when a scan targets a non-existent root directory.

    Raises:
        NotFoundError: Always.
    """

    # 1. Raise structured NotFoundError wrapping a FileNotFoundError exception
    raise NotFoundError(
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
    )


_DESIGN_NOTES = """
# raise_collect_paths_not_found_error — Missing Scan Root Diagnostic

## Purpose
Shared by every scanner that walks a tree (`collect_paths`, `collect_files`,
`collect_dirs`, `iter_paths`).

## One Card for Four Scanners
The how-to-fix text names no function, since all four share this card.
"""
