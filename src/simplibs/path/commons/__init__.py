from .to_path import to_path
from .is_valid_suffix import is_valid_suffix
from .find_filename_problem import find_filename_problem
from .build_not_a_path_exception import build_not_a_path_exception
from .build_path_rule_exception import build_path_rule_exception
from .check_path import check_path


_DESIGN_NOTES = """
# Path Commons Sub-Package

## Purpose
Bricks used by more than one top folder: `logic/`, `rules/` and `shared_api/`.
One definition of "a usable path", of a suffix, of a file-name problem and of a
path rule's failure card.

## Internal Components Registry

| Component | Type | Description |
| :--- | :--- | :--- |
| `to_path` | Function | A `str` or `Path` into a `Path`, or None. |
| `is_valid_suffix` | Function | The shape of a file suffix. |
| `find_filename_problem` | Function | Why a string is not a usable file name. |
| `build_not_a_path_exception` | Function | The card for a value that is not a path. |
| `build_path_rule_exception` | Function | The failure card of a path rule. |
| `check_path` | Function | A filesystem check that answers False instead of raising. |
| `_find_length_problem` | Function | The length limits, private to `find_filename_problem`. |
| `_find_windows_name_problem` | Function | The Windows name rules, private to `find_filename_problem`. |
| `_constants` | Folder | Values of the file-name rules. |
"""
