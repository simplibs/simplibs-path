from pathlib import Path
from simplibs.validate import validate_call
# Outers
from ...annotations import PathLike
from ...exceptions import SimplibsPathError
# Inners
from .change_suffix import change_suffix
from .normalize_path import normalize_path
from .relativize_path import relativize_path


@validate_call(exception=SimplibsPathError)
def rebase_path(
    path: PathLike,
    *,
    source_root: PathLike,
    target_root: PathLike,
    new_suffix: str | None = None,
) -> Path:
    """Map a path inside one root directory to the same place inside another.

    `src/pkg/a.py` with `source_root="src"`, `target_root="out"` becomes
    `out/pkg/a.py` — the "where does the output of this input go" step of
    an extraction pipeline. Nothing is created on the disk.

    Args:
        path: The path inside `source_root`.
        source_root: The directory `path` currently lives in.
        target_root: The directory the result should live in.
        new_suffix: If given, the suffix of the result is replaced (see
            `change_suffix`); `None` keeps the original name.

    Returns:
        The rebased `Path`: the target root resolved, the part below it as in
        `relativize_path` (a symlink keeps its own name).

    Raises:
        ParamError: If `path` is not located inside `source_root`, or
            `new_suffix` is malformed.
        AccessError: If any of the paths cannot be normalized.
    """

    # 1. Where the path lies inside the source tree (its final name kept)
    relative = relativize_path(path, root=source_root)

    # 2. The tree it moves to
    normalized_target = normalize_path(target_root)

    # 3. Re-attach the relative part to the target root
    rebased = normalized_target / relative

    # 4. Optionally replace the suffix
    if new_suffix is not None:
        return change_suffix(rebased, new_suffix)
    return rebased


_DESIGN_NOTES = """
# rebase_path — Source Tree to Target Tree

## Purpose
The path arithmetic behind "mirror this tree somewhere else": each
collected input path is mapped to its output path, keeping the structure
below the root and optionally swapping the extension (`.py` → `.md`).

## Pure Path Arithmetic
No directory is created and nothing is checked for existence. Creating the
parent directory is a separate, explicit step (`ensure_parent_dir`), so a
pipeline can compute all targets first, check them, and only then write.

## The Relative Part Comes From `relativize_path`
Both functions answer "where does it lie inside the root" the same way, and
raise the same error when it does not.

## `new_suffix=None` vs `""`
`None` means "keep the name as is"; an empty string means "remove the
suffix" — two different, both meaningful requests, which is why the
default is not an empty string.
"""
