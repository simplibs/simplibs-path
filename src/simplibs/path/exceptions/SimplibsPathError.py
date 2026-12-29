class SimplibsPathError(Exception):
    """Marks every exception raised by simplibs-path.

    It is mixed into each error card the library raises and into the refusals
    of its validated functions and actions, so a caller can catch everything
    that came from this library with one `except SimplibsPathError`.
    """


_DESIGN_NOTES = """
# SimplibsPathError — Origin Marker of simplibs-path

## Purpose
A tag that says "this exception came from simplibs-path". It inherits only
from `Exception` and has no body: each card composes it with its own class
(`ParamError`, `AccessError`, ...) and builtin (`ValueError`, `OSError`, ...).

## What It Does Not Cover
A plain `TypeError` of Python for a missing or extra argument, and the card of
a rule you wrap into `NameIs` and its siblings, which belongs to the library
that built that rule.
"""
