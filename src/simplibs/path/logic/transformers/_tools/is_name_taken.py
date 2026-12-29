import os
from pathlib import Path


def is_name_taken(path: Path) -> bool:
    """Check whether a directory entry of this name exists, a dangling link included.

    Args:
        path: A normalized entry path.

    Returns:
        True if the entry exists, False if it does not.
    """

    # 1. `lstat` sees the entry itself, not what a link points to
    try:
        os.lstat(path)

    # 2. Nothing is there; a refusal of the OS stays an error
    except (FileNotFoundError, NotADirectoryError):
        return False

    return True


_DESIGN_NOTES = """
# is_name_taken — A Free Name Must Be Proven Free

## Purpose
`os.path.lexists` answers False for every `OSError`, so a name that is too long
or cannot be looked at would be reported as free.
"""
