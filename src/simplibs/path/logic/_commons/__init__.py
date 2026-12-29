from .resolve_path import resolve_path
from .stat_or_none import stat_or_none


_DESIGN_NOTES = """
# Logic Commons Sub-Package

## Purpose
Small bricks shared by several domains of `logic/`.

## Internal Components Registry

| Component      | Type     | Description                                        |
| :------------- | :------- | :------------------------------------------------- |
| `resolve_path` | Function | `Path.resolve()` that raises for a symlink loop.   |
| `stat_or_none` | Function | `stat` of a path, `None` when nothing is there.    |
"""
