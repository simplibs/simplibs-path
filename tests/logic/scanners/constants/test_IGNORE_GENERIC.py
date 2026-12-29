from simplibs.path.logic.scanners.constants import DEFAULT_IGNORE_NAMES, IGNORE_GENERIC


def test_ignore_generic_contents() -> None:
    assert IGNORE_GENERIC == frozenset({"_build", "build", "dist", "env", "out", "site", "target"})


def test_ignore_generic_is_not_part_of_the_default() -> None:
    assert IGNORE_GENERIC.isdisjoint(DEFAULT_IGNORE_NAMES)


def test_ignore_generic_is_immutable() -> None:
    assert isinstance(IGNORE_GENERIC, frozenset)
