from simplibs.actions import create_action
# Outers
from ..exceptions import SimplibsPathError
from ..logic.ensure import ensure_file


EnsureFile = create_action(
    ensure_file,
    main_param="path",
    class_name="EnsureFile",
    exception=SimplibsPathError,
)
"""Action wrapping `ensure_file` — guarantees a file (and its parent directory) exists."""


_DESIGN_NOTES = """
# EnsureFile — Action Over `ensure_file`

## Purpose
`EnsureFile(create=False)` is also a pure precondition: it passes an existing file on, or raises `NotFoundError`.

## Shape
Main input: `path`. Options: `create`. Path in, the existing file `Path` out.

## Changes the Disk
This action creates a missing file and its directories.
"""
