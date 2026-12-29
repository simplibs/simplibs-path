from pathlib import Path
from typing import Callable


PathPredicate = Callable[[Path], bool]
"""A `(Path) -> bool` predicate: a plain function, a lambda, or any `Rule`.

A `Rule` instance is callable (`Rule.__call__` delegates to `is_valid`), so
rules such as `HasSuffix(".py") & ~IsHidden()` fit this type directly —
no special protocol is needed.
"""


_DESIGN_NOTES = """
# PathPredicate — what a path filter may be

## Purpose
The annotation of `include_filter`, `exclude_filter` and `filter_paths`'s
`rule`: anything callable with one `Path` that returns a truthy/falsy answer.

---

## 1. "Callable" Is the Whole Contract
Every `Rule` is callable, so no protocol of its own is needed, and
`@validate_call` checks `Callable[...]` as "is callable" (argument and return
types are never inspected).

## 2. Resolved Once, Outside the Loop
Consumers (the scanners, `filter_paths`) resolve the predicate a single time
via `as_path_predicate`, which unwraps a `Rule` to its bound `is_valid` and
skips the extra Python call of `Rule.__call__` per entry.
"""
