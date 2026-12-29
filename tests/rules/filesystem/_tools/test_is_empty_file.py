from pathlib import Path
from simplibs.path.rules.filesystem._tools import is_empty_file


def test_only_an_existing_file_without_content_is_empty(tmp_path: Path) -> None:
    file = tmp_path / "a"
    assert is_empty_file(file) is False
    file.touch()
    assert is_empty_file(file) is True
    file.write_text("x")
    assert is_empty_file(file) is False
    assert is_empty_file(tmp_path) is False
