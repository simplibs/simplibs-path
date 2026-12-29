from typing import Final


IGNORE_BUILD: Final[frozenset[str]] = frozenset({
    "*.egg-info",
    ".cache",
    ".coverage",
    ".coverage.*",
    ".eggs",
    ".gradle",
    ".hypothesis",
    ".ipynb_checkpoints",
    ".mypy_cache",
    ".next",
    ".nox",
    ".nuxt",
    ".pytest_cache",
    ".pytype",
    ".ruff_cache",
    ".serverless",
    ".terraform",
    ".tox",
    "__pycache__",
    "htmlcov",
})
"""Caches, coverage data and tool output that are unambiguous by name.

Entries containing `*`, `?` or `[` are glob patterns (`*.egg-info`).
"""


_DESIGN_NOTES = """
# IGNORE_BUILD — Generated Artifacts With Unmistakable Names

## Purpose
Everything here is produced by a tool, never written by hand, and its name
says so (`__pycache__`, `.mypy_cache`, `htmlcov`).

## What Belongs Here
`build`, `dist`, `site` and `_build` are in `IGNORE_GENERIC`: they are output
folders in many projects but ordinary source folders in others, and hiding
them by default would silently drop content. `.coverage` is a file, and
`.coverage.*` and `*.egg-info` are glob patterns.
"""
