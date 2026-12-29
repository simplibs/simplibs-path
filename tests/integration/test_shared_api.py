import importlib
import pytest

from simplibs.path import shared_api
from simplibs.path.commons import to_path
from simplibs.path.commons import is_valid_suffix
from simplibs.path.commons import build_not_a_path_exception, build_path_rule_exception, check_path


def test_tools_exports_expected_names() -> None:
    assert shared_api.__all__ == [
        "to_path",
        "is_valid_suffix",
        "check_path",
        "build_path_rule_exception",
        "build_not_a_path_exception",
    ]

    assert all(hasattr(shared_api, name) for name in shared_api.__all__)


def test_tools_re_exports_original_objects() -> None:
    assert shared_api.to_path is to_path
    assert shared_api.is_valid_suffix is is_valid_suffix
    assert shared_api.check_path is check_path
    assert shared_api.build_path_rule_exception is build_path_rule_exception
    assert shared_api.build_not_a_path_exception is build_not_a_path_exception


_NAMES = ["to_path", "is_valid_suffix", "check_path", "build_path_rule_exception", "build_not_a_path_exception"]


def test_tools_exports_exactly_the_documented_names() -> None:
    assert sorted(shared_api.__all__) == sorted(_NAMES)


@pytest.mark.parametrize("name", _NAMES)
def test_every_exported_name_is_importable_and_callable(name: str) -> None:
    assert callable(getattr(shared_api, name))


@pytest.mark.parametrize(
    "name, module",
    [
        ("to_path", "simplibs.path.commons"),
        ("is_valid_suffix", "simplibs.path.commons"),
        ("check_path", "simplibs.path.commons"),
        ("build_path_rule_exception", "simplibs.path.commons"),
        ("build_not_a_path_exception", "simplibs.path.commons"),
    ],
)
def test_tools_is_a_facade_it_re_exports_the_original_objects(name: str, module: str) -> None:
    assert getattr(shared_api, name) is getattr(importlib.import_module(module), name)


def test_the_package_root_does_not_export_the_tools() -> None:
    import simplibs.path as root

    assert not any(hasattr(root, name) for name in _NAMES)