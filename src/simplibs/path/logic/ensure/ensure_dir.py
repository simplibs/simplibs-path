import stat
from pathlib import Path
from simplibs.validate import validate_call
# Outers
from ...annotations import PathLike
from ...exceptions import SimplibsPathError
from .._commons import stat_or_none
from ..transformers import normalize_path
# Inners
from ._tools import find_blocking_file
from ._validations import raise_ensure_dir_error, raise_ensure_dir_not_a_dir_error


@validate_call(exception=SimplibsPathError)
def ensure_dir(
    path: PathLike,
) -> Path:
    """Guarantee that a directory exists, creating it (and any missing
    parents) if necessary.

    Args:
        path: The directory path to guarantee.

    Returns:
        The normalized, guaranteed-to-exist directory `Path`.

    Raises:
        StateError: If something that is not a directory (a file) stands at
            the path or at a place above it.
        AccessError: If the directory cannot be created due to
            insufficient permissions or another OS-level failure.
    """

    # 1. Normalize the target path
    normalized_path = normalize_path(path)

    # 2. Already exists — must be a directory, not a file
    try:
        found = stat_or_none(normalized_path)
    except OSError as caught_exc:
        raise_ensure_dir_error(normalized_path, caught_exc)
    if found is not None:
        if not stat.S_ISDIR(found.st_mode):
            raise_ensure_dir_not_a_dir_error(normalized_path)
        return normalized_path

    # 3. Create the directory (and parents) if missing
    try:
        normalized_path.mkdir(parents=True, exist_ok=True)

    # 4. Creation failed
    except OSError as caught_exc:

        # 4.1 A file stands at the path or above it — a state problem, not a permission problem
        blocking_file = find_blocking_file(normalized_path)
        if blocking_file is not None:
            raise_ensure_dir_not_a_dir_error(blocking_file)

        # 4.2 Permissions, a read-only disk, a name that is too long, ...
        raise_ensure_dir_error(normalized_path, caught_exc)

    # 5. Return the guaranteed directory
    return normalized_path


_DESIGN_NOTES = """
# ensure_dir — "This Directory Exists Now"

## Purpose
Turns "I need this folder" into one step that either succeeds or explains
why not. Returns the normalized path, so it chains
(`NormalizePath >> EnsureDir >> CollectFiles`).

---

## 1. A State Problem Is Not a Permission Problem
A file in the way, at the path itself or above it, is a `StateError` (step 4.1),
not an `AccessError` with advice about permissions. It is looked for after
`mkdir` failed, so the usual successful call pays nothing for it, and a file
created in the gap since step 2 is reported the same way.

## 2. The Check Uses `stat_or_none`
`Path.exists()` answers differently across Python versions for a path the OS
refuses to look at (it raises up to 3.13 and returns False from 3.14).
`stat_or_none` tells "missing" from "refused" the same way everywhere, so a
refused path is always an `AccessError`.

## 3. A Symlink Is Followed
`normalize_path` resolves symlinks first, so `ensure_dir("link")` for a
dangling link creates the directory the link *points to*. That is the
consistent meaning of "this path" everywhere in the library.

## 4. Idempotent
Calling it on an existing directory touches nothing and costs one `stat`.
"""
