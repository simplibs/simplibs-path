from pathlib import Path


def is_empty_file(path: Path) -> bool:
    """Check whether a path is a regular file of size zero.

    Args:
        path: The path to check.

    Returns:
        True for an existing regular file without content.
    """

    # 1. A regular file, then its size
    return path.is_file() and path.stat().st_size == 0


_DESIGN_NOTES = """
# is_empty_file — The Check Behind `IsEmptyFile`

## Purpose
`check_path` turns a refusal of the OS into False.
"""
