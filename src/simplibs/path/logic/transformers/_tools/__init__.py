from .is_name_taken import is_name_taken
from .split_name import split_name


_DESIGN_NOTES = """
# Path Transformers Tools

## Purpose
Steps of the transformers.

## Internal Components Registry

| Component | Type | Description |
| :--- | :--- | :--- |
| `is_name_taken` | Function | Does a directory entry of this name exist. |
| `split_name` | Function | Stem and suffix, keeping `.tar.gz` together. |
"""
