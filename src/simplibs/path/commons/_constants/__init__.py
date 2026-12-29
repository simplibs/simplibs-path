from .MAX_NAME_LENGTH import MAX_NAME_LENGTH
from .WINDOWS_FORBIDDEN_CHARS import WINDOWS_FORBIDDEN_CHARS
from .WINDOWS_RESERVED_NAMES import WINDOWS_RESERVED_NAMES


_DESIGN_NOTES = """
# Path Commons Constants

## Purpose
The values behind the file-name rules.

## Internal Components Registry

| Component | Type | Description |
| :--- | :--- | :--- |
| `MAX_NAME_LENGTH` | Constant | Longest name common filesystems accept. |
| `WINDOWS_FORBIDDEN_CHARS` | Constant | Characters Windows forbids in names. |
| `WINDOWS_RESERVED_NAMES` | Constant | Device names Windows reserves. |
"""
