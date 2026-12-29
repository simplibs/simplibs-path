from pathlib import Path
from simplibs.validate import validate_call
# Outers
from ...annotations import PathLike
from ...exceptions import SimplibsPathError
# Inners
from ._validations import raise_path_not_within_root_error
from .normalize_entry_path import normalize_entry_path
from .normalize_path import normalize_path


@validate_call(exception=SimplibsPathError)
def relativize_path(
    path: PathLike,
    *,
    root: PathLike,
) -> Path:
    """Express a path relative to a root directory.

    Folders are resolved (symlinks followed), but the final name of `path` is
    kept as written: a link found inside `root` stays that link, wherever it
    points. For the location a link leads to, call `normalize_path` first.

    Args:
        path: The path to relativize.
        root: The directory the result is relative to.

    Returns:
        The path relative to `root` (`Path(".")` when both are the same).

    Raises:
        ParamError: If `path` is not located inside `root`.
        AccessError: If either path cannot be normalized.
    """

    # 1. The root is resolved all the way; the path keeps its final name
    normalized_root = normalize_path(root)
    if Path(path).name in ("", ".."):
        normalized_path = normalize_path(path)
    else:
        normalized_path = normalize_entry_path(path)

    # 2. The usual case: the entry lies inside the root
    if normalized_path.is_relative_to(normalized_root):
        return normalized_path.relative_to(normalized_root)

    # 3. Another spelling of the root itself, such as a link pointing to it
    if normalize_path(path) == normalized_root:
        return Path(".")

    # 4. Not inside the root — report it instead of a bare pathlib error
    raise_path_not_within_root_error(normalized_path, normalized_root)


_DESIGN_NOTES = """
# relativize_path — Path Relative to a Root

## Purpose
Shows a collected path as it appears inside the scanned tree
(`src/a/b.py`, not `/home/me/project/src/a/b.py`) — for reports, logs and
as the first half of `rebase_path`.

## The Final Name Is Kept
A scan returns symlinked files by their own name. Resolving that name would
reject a link pointing out of the tree, and would silently rename a link
pointing inside it (`alias.py` → `a.py`). The folders are resolved, so two
spellings of the same directory still compare as equal.

## Not a Containment Check
A link inside `root` may lead outside it. `is_within` answers that question
and follows the link.
"""
