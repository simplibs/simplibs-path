import os
from pathlib import Path
from simplibs.validate import validate_call
# Outers
from ...annotations import PathLike
from ...exceptions import SimplibsPathError
from .._commons import resolve_path
# Inners
from ._validations import raise_normalize_path_error


@validate_call(exception=SimplibsPathError)
def normalize_path(
    path: PathLike,
    *,
    resolve_symlinks: bool = True,
) -> Path:
    """Normalize a path into an absolute, user-expanded `Path`.

    Args:
        path: The path to normalize.
        resolve_symlinks: If True (default), symlinks are followed and the
            real location is returned. If False, the result is only made
            absolute and `..`/`.` are collapsed lexically — symlinks stay
            as they are.

    Returns:
        An absolute `Path` — `~` expanded, relative components collapsed
        and (by default) symlinks resolved. The path does not have to exist.

    Raises:
        AccessError: If the path cannot be resolved (an OS-level error, a
            symlink loop, or invalid text such as an embedded null byte).
    """

    # 1. A null byte is invalid in every path — report it the same way in both modes
    if "\0" in str(path):
        raise_normalize_path_error(path, ValueError("embedded null byte"))

    # 2. Expand user (~) and make the path absolute
    try:
        expanded = Path(path).expanduser()

        # 2.1 Follow symlinks and collapse ".." through the real filesystem
        if resolve_symlinks:
            return resolve_path(expanded)

        # 2.2 Purely lexical — absolute and collapsed, symlinks untouched
        return Path(os.path.abspath(expanded))

    # 3. Catch OS-level failures, symlink loops and invalid path text
    except (OSError, RuntimeError, ValueError) as caught_exc:
        raise_normalize_path_error(path, caught_exc)


_DESIGN_NOTES = """
# normalize_path — the Library's Single Path Normalizer

## Purpose
Every function that touches the disk starts here, so all of them agree on
what "the same path" means. It does not require the path to exist.

---

## 1. `resolve_symlinks`
`resolve_symlinks=False` keeps a symlinked location as written
(`data -> /mnt/storage` stays `data`). Resolving is the default, because the
scanners resolve their root, and entries agree with a root passed to
`rebase_path` or `relativize_path` only if both are resolved the same way.

## 2. Why the Null Byte Is Checked Explicitly
`Path.resolve()` raises `ValueError` for it, but `os.path.abspath` (the
non-resolving branch) does not. Checking first makes both modes fail
identically, with the same card.

## 3. Symlink Loops
Up to Python 3.12 `resolve()` raises `RuntimeError` for a loop; from 3.13 it
returns the path unchanged. `resolve_path` turns the second case back into an
error, so a loop is an `AccessError` on every version. An unknown `~user` is a
`RuntimeError` too.

## 4. Errors Are `AccessError`, Not `ValidationError`
A bad *type* or a blank string never gets here — the `PathLike` annotation
rejects it with a `ValidationError` before the body runs. What remains is
the environment refusing to resolve a well-formed path.
"""
