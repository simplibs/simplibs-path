from collections.abc import Iterable
from pathlib import Path
from simplibs.validate import validate_call
# Outers
from ...annotations import PathPredicate
from ...exceptions import SimplibsPathError
# Inners
from ._tools import as_path_predicate


@validate_call(exception=SimplibsPathError, materialize_iterators=True)
def filter_paths(
    paths: Iterable[Path],
    rule: PathPredicate,
) -> list[Path]:
    """Keep only the paths that satisfy a Rule or callable predicate.

    Args:
        paths: The paths to filter — any iterable, also a generator such as
            the result of `iter_paths`; it is read once.
        rule: A `Rule` or `(Path) -> bool` callable. A path is kept when it
            returns a truthy value.

    Returns:
        A new list with the paths satisfying `rule`, in their original order.
    """

    # 1. Resolve the predicate once, outside the loop
    predicate = as_path_predicate(rule)

    # 2. Keep only the paths satisfying it
    return [path for path in paths if predicate(path)]


_DESIGN_NOTES = """
# filter_paths — Filter an Existing List of Paths

## Purpose
`collect_paths` filters while scanning. `filter_paths` filters a list you
already have — the result of an earlier step, or paths from elsewhere —
which is what `CollectFiles() >> FilterPaths(rule=...)` needs.

## Signature Decisions
* **`rule` is required.** Without a rule the call would only copy the list,
  which as an action could only be a mistake.
* **`Iterable[Path]` with `materialize_iterators=True`.** A generator is read
  once into a tuple, so it can be both validated and filtered; without the
  switch the validation would consume it.
"""
