# Outers
from ..commons import (
    to_path,
    is_valid_suffix,
    build_not_a_path_exception,
    build_path_rule_exception,
    check_path,
)

__all__ = [
    # turning a value into a path
    "to_path",
    # judging the shape of a suffix
    "is_valid_suffix",
    # building your own path rules
    "check_path",
    "build_path_rule_exception",
    "build_not_a_path_exception",
]


_DESIGN_NOTES = """
# Path Shared API Sub-Package

## Purpose
The building blocks the library itself uses to write path rules and
path-aware functions, shared with other libraries of the simplibs family
(`simplibs-file`) and open to anyone who writes a rule of their own. It is
reachable only on request — the root does not re-export it:

    from simplibs.path.shared_api import to_path, build_path_rule_exception

* `to_path(value)` — a `str`/`Path` becomes a `Path`; anything unusable
  (a blank string, a null byte, another type) becomes `None`, never an exception.
* `check_path(value, check)` — run a filesystem check on a value and answer
  `False` instead of raising; the wrapper every filesystem rule needs.
* `build_path_rule_exception(...)`, `build_not_a_path_exception(...)` — the
  failure card of a path rule, covering both "not a path at all" and "a path
  that fails the rule".
* `is_valid_suffix(suffix)` — the one definition of "what a suffix looks like"
  that `change_suffix` and `HasSuffix` share; `""` (no suffix) is valid.

## A Facade
Nothing lives here: the five functions are written in `commons/` and are only
re-exported. Their internal location can change without breaking anyone; what
this package exports is the contract.

## One Rule: Nothing Inside `path` Imports From Here
Internal modules import from `commons/` directly.

## Internal Components Registry

| Component | Type | Description |
| :--- | :--- | :--- |
| `to_path` | Function | A value into a `Path`, or None. |
| `is_valid_suffix` | Function | The shape of a suffix. |
| `check_path` | Function | A filesystem check without exceptions. |
| `build_path_rule_exception` | Function | The failure card of a path rule. |
| `build_not_a_path_exception` | Function | The card for a non-path. |

## Why Not the Root or `rules`
* The root exports the functions a USER calls on paths; these are for AUTHORS
  of rules, and a suffix-shape check is a predicate on text, not on a path.
* `rules.__all__` lists rules; mixing in functions would break
  `from simplibs.path.rules import *` and every "all of these are rules" assumption.

## Deliberately Not Here (Yet)
`PathPartIs` (a base class with protected hooks — exporting it is a promise
about its interface), `as_path_predicate`, `find_filename_problem`, `ScanEntry`:
nothing outside the library needs them today.

## Why the Name `shared_api`
It is the name every simplibs library uses for what it shares with other
libraries of the family without making it part of its root.

## Domain Folder: `__all__`
As `rules` and `actions`, this package defines `__all__` and is not
re-exported from the package root.
"""
