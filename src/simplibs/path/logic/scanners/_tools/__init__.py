from .as_path_predicate import as_path_predicate
from .build_ignore_matcher import build_ignore_matcher
from .is_link_like import is_link_like
from .walk_tree import walk_tree
from .generate_paths import generate_paths
from .resolve_scan_root import resolve_scan_root
from .scan_paths import scan_paths


_DESIGN_NOTES = """
# Path Scanners Tools

## Purpose
The steps every scanner is made of.

## Internal Components Registry

| Component | Type | Description |
| :--- | :--- | :--- |
| `as_path_predicate` | Function | A `Rule` or callable as the fastest `(Path) -> bool`. |
| `build_ignore_matcher` | Function | `is_ignored(name)` from names and patterns. |
| `is_link_like` | Function | A symlink or a Windows junction. |
| `walk_tree` | Function | The safe, iterative walk of a tree. |
| `generate_paths` | Function | Type and filter selection over the walk. |
| `resolve_scan_root` | Function | Fail early on a root that cannot be scanned. |
| `scan_paths` | Function | Prepare a scan, shared by all scanners. |
"""
