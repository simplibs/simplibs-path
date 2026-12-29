from typing import Any
import pytest
from simplibs.path.commons import is_valid_suffix


@pytest.mark.parametrize("suffix", ["", ".py", ".txt", ".tar.gz", ".v2", ".PY", ".a b", ".é"])
def test_is_valid_suffix_accepts_suffix_shapes(suffix: Any) -> None:
    assert is_valid_suffix(suffix) is True


@pytest.mark.parametrize("suffix", [".", "py", "txt", "/x", ".a/b", ".a\\b", ".a\0b", " .py", "a.py"])
def test_is_valid_suffix_rejects_everything_else(suffix: Any) -> None:
    assert is_valid_suffix(suffix) is False
