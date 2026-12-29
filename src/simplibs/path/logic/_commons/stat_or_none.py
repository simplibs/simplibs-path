import os
from pathlib import Path


def stat_or_none(path: Path) -> os.stat_result | None:
    """Return the `stat` of a path, or None if nothing is there.

    Args:
        path: A normalized path.

    Returns:
        The `os.stat_result`, or `None` for a missing path (or a file standing
        where a folder of the path should be).
    """

    # 1. Ask the filesystem
    try:
        return os.stat(path)

    # 2. Nothing is there; every other refusal of the OS stays an error
    except (FileNotFoundError, NotADirectoryError):
        return None


_DESIGN_NOTES = """
# stat_or_none — "Missing" Is Not "Refused"

## Purpose
`Path.exists()`, `is_dir()` and `is_file()` raise for a refused path (no
permission, a name too long) up to Python 3.13 and return False from 3.14.
This helper behaves the same on every version: missing gives `None`, a refusal
raises `OSError`, which the caller turns into its own card.
"""
