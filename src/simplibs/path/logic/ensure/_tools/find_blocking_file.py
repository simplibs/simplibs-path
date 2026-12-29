import os
from pathlib import Path


def find_blocking_file(path: Path) -> Path | None:
    """Return the entry that stands where a directory is needed, or None.

    Args:
        path: A normalized directory path.

    Returns:
        `path` itself or the nearest entry above it that exists and is not a
        directory; `None` if there is none, or if the OS refuses to tell.
    """

    # 1. The nearest existing entry decides, from the path upwards
    for candidate in (path, *path.parents):
        if os.path.lexists(candidate):
            return None if os.path.isdir(candidate) else candidate

    # 2. Nothing on the way can be seen
    return None


_DESIGN_NOTES = """
# find_blocking_file — Who Stands in the Way

## Purpose
`mkdir` reports a file in the middle of a path as a different `OSError` than a
file at its end, and differently on each system. Looking at the disk after a
failure gives one answer: a file in the chain is a state problem (`StateError`),
anything else is an access problem (`AccessError`).

## Only the Nearest Existing Entry
Once a directory is found on the way up, everything above it is a directory
too, so the search stops there.
"""
