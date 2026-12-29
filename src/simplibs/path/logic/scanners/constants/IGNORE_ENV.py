from typing import Final


IGNORE_ENV: Final[frozenset[str]] = frozenset({
    ".direnv",
    ".env",
    ".poetry",
    ".venv",
    ".virtualenv",
    "__pypackages__",
    "node_modules",
    "venv",
})
"""Virtual environments and installed dependencies — plus the `.env` secrets file."""


_DESIGN_NOTES = """
# IGNORE_ENV — Environments and Dependencies

## Purpose
Installed third-party code (`venv`, `node_modules`, `__pypackages__`) dwarfs
the project itself and is never part of its sources.

## What Belongs Here
* **`env` is in `IGNORE_GENERIC`.** It is too common as an ordinary folder name
  (`src/env/`, `config/env/`) to be hidden by default.
* **`.env` is here.** It is usually a *file* (dotenv secrets), and names apply
  to files too, so a scan does not pick up secrets by accident.
"""
