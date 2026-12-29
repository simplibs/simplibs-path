from pathlib import Path
from simplibs.validate import validate_call
# Outers
from ...annotations import PathLike
from ...exceptions import SimplibsPathError
# Inners
from ._validations import raise_path_has_no_name_error
from .normalize_path import normalize_path


@validate_call(exception=SimplibsPathError)
def normalize_entry_path(
    path: PathLike,
) -> Path:
    """Normalize the path of a directory ENTRY — resolve its folder, keep its own name as written.

    `normalize_path` follows symlinks all the way, which is right when you mean
    "the content behind this path". This function is for operations on the
    *entry itself* — deleting, renaming, moving, checking whether a name is
    taken — where a symlink in the final position must stay a symlink:
    `delete_file("link")` must remove the link, not the file it points to.

    Args:
        path: The path of the entry.

    Returns:
        An absolute `Path`: `~` expanded, relative parts collapsed, symlinks
        in the *directory part* resolved, the final name untouched. The entry
        does not have to exist.

    Raises:
        ParamError: If `path` has no final name (a filesystem root).
        AccessError: If the directory part cannot be resolved.
    """

    # 1. A bare "~name" is a whole folder, and a null byte is invalid everywhere
    entry = Path(path)
    if "\0" in str(entry) or (len(entry.parts) == 1 and entry.name.startswith("~")):
        entry = normalize_path(entry, resolve_symlinks=False)

    # 2. A path with a name: resolve only the folder, the final name stays as written
    if entry.name not in ("", ".."):
        return normalize_path(entry.parent) / entry.name

    # 3. ".", ".." and a root have no name of their own — resolve them as a whole
    resolved = normalize_path(entry)
    if not resolved.name:
        raise_path_has_no_name_error(resolved)
    return resolved


_DESIGN_NOTES = """
# normalize_entry_path — Normalizing a Name, Not Its Target

## Purpose
Two different questions hide behind "normalize this path":
* *Where is the content?* — `normalize_path` (symlinks resolved all the way).
* *Which directory entry is this?* — this function (the folder resolved, the
  final name kept).

Operations on entries (`delete_file`, `move_file`, `make_unique_path`) need the
second one; reading and writing content needs the first.

## One Definition for Every Entry Operation
A dangling link `out.txt -> nowhere` must be judged as the name `out.txt`, not
as `.../nowhere`. `make_unique_path` relies on this, and `simplibs-file`
shares the function.

## Why Not `normalize_path(resolve_symlinks=False)`
That is purely lexical: a symlinked *directory* above the entry stays
unresolved, and `link/../x` collapses to `x` next to the link, while the
system looks for `x` next to the link's target. An operation on the entry would
then hit a different file. The folder part is therefore resolved through the
filesystem, `..` included.
"""
