from simplibs.path.commons._constants import WINDOWS_RESERVED_NAMES


def test_windows_reserved_names_contents() -> None:
    expected = {"CON", "PRN", "AUX", "NUL", "CONIN$", "CONOUT$"}
    expected |= {f"COM{n}" for n in "0123456789¹²³"} | {f"LPT{n}" for n in "0123456789¹²³"}
    assert WINDOWS_RESERVED_NAMES == frozenset(expected)
    assert all(name == name.upper() for name in WINDOWS_RESERVED_NAMES)
    assert len(WINDOWS_RESERVED_NAMES) == 32


def test_windows_reserved_names_is_immutable() -> None:
    assert isinstance(WINDOWS_RESERVED_NAMES, frozenset)
