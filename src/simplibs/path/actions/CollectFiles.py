from simplibs.actions import create_action
# Outers
from ..exceptions import SimplibsPathError
from ..logic.scanners import collect_files


CollectFiles = create_action(
    collect_files,
    main_param="root_dir",
    class_name="CollectFiles",
    exception=SimplibsPathError,
)
"""Action wrapping `collect_files` — collects only the files of a tree into a sorted list."""


_DESIGN_NOTES = """
# CollectFiles — Action Over `collect_files`

## Purpose
The type flags are not part of the signature of `collect_files`, so `CollectFiles`
cannot be made to collect directories.

## Logging
Logging stays on (the `create_action` default). The result is a list that can hold tens of thousands of paths,
but `log_this` shortens large arguments and results (10 items per container plus the total count), so one call
writes a short record instead of the whole list.

## Shape
Main input: `root_dir`. Options: those of `collect_files`. Directory in, sorted `list[Path]` out.
"""
