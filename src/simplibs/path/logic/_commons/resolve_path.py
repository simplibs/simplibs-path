import errno
import os
from pathlib import Path


_WINDOWS_LINK_LOOP = 1921


def resolve_path(path: Path) -> Path:
    """Resolve a path, raising for a symlink loop on every Python version.

    Args:
        path: The path to resolve.

    Returns:
        The absolute path with symlinks followed; it does not have to exist.
    """

    # 1. Follow symlinks (up to Python 3.12 a loop raises here)
    resolved = path.resolve()

    # 2. From Python 3.13 a loop comes back unresolved, so ask the filesystem about it
    try:
        os.stat(resolved)

    # 3. Only a loop matters here; a missing or locked path is still a valid result
    except OSError as caught_exc:
        if caught_exc.errno == errno.ELOOP or getattr(caught_exc, "winerror", None) == _WINDOWS_LINK_LOOP:
            raise

    return resolved


_DESIGN_NOTES = """
# resolve_path — One Meaning of "Resolve"

## Purpose
`normalize_path` and `is_within` must both refuse a symlink loop. From Python
3.13 `Path.resolve()` no longer does, so one extra `stat` restores it.
"""
