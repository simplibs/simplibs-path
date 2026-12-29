from .IGNORE_BUILD import IGNORE_BUILD
from .IGNORE_ENV import IGNORE_ENV
from .IGNORE_GENERIC import IGNORE_GENERIC
from .IGNORE_IDE import IGNORE_IDE
from .IGNORE_SYSTEM import IGNORE_SYSTEM
from .IGNORE_VCS import IGNORE_VCS
from .DEFAULT_IGNORE_NAMES import DEFAULT_IGNORE_NAMES


_DESIGN_NOTES = """
# Scanner Constants

## Purpose
The names a scan can skip. They are public: the package root exports them.

## Internal Components Registry

| Component | Type | Description |
| :--- | :--- | :--- |
| `IGNORE_BUILD` | Constant | Caches and tool output. |
| `IGNORE_ENV` | Constant | Environments, dependencies, `.env`. |
| `IGNORE_GENERIC` | Constant | Output folders that may also be sources; opt in. |
| `IGNORE_IDE` | Constant | Editor settings. |
| `IGNORE_SYSTEM` | Constant | OS housekeeping. |
| `IGNORE_VCS` | Constant | Version control metadata. |
| `DEFAULT_IGNORE_NAMES` | Constant | What every scan skips by default. |
"""
