import importlib
from pathlib import Path

import pytest

PACKAGE_NAME = "path"  # the part after `simplibs.`, filled in by the generator

package = importlib.import_module(f"simplibs.{PACKAGE_NAME}")

# The public names, written out by hand. Adding or removing one is a decision.
EXPECTED: set[str] = {
    "normalize_entry_path",
    "normalize_path",
    "rebase_path",
    "relativize_path",
    "change_suffix",
    "make_unique_path",
    "is_empty_dir",
    "is_hidden_path",
    "is_path_readable",
    "is_path_writable",
    "is_valid_filename",
    "is_within",
    "ensure_dir",
    "ensure_file",
    "ensure_parent_dir",
    "collect_paths",
    "collect_files",
    "collect_dirs",
    "iter_paths",
    "filter_paths",
    "DEFAULT_IGNORE_NAMES",
    "IGNORE_BUILD",
    "IGNORE_ENV",
    "IGNORE_GENERIC",
    "IGNORE_IDE",
    "IGNORE_SYSTEM",
    "IGNORE_VCS",
    "PathLike",
    "PathPredicate",
    "RecursionDepth",
    "SimplibsPathError",
}
SUBPACKAGES: set[str] = {
    "actions",
    "annotations",
    "commons",
    "exceptions",
    "logic",
    "rules",
    "shared_api",
}
CALLABLES: tuple[str, ...] = (
    "normalize_entry_path",
    "normalize_path",
    "rebase_path",
    "relativize_path",
    "change_suffix",
    "make_unique_path",
    "is_empty_dir",
    "is_hidden_path",
    "is_path_readable",
    "is_path_writable",
    "is_valid_filename",
    "is_within",
    "ensure_dir",
    "ensure_file",
    "ensure_parent_dir",
    "collect_paths",
    "collect_files",
    "collect_dirs",
    "iter_paths",
    "filter_paths",
)
CLASSES: tuple[str, ...] = ("SimplibsPathError",)
DOMAINS: dict[str, set[str]] = {
    "actions": {
        "NormalizeEntryPath",
        "NormalizePath",
        "RebasePath",
        "RelativizePath",
        "ChangeSuffix",
        "MakeUniquePath",
        "EnsureDir",
        "EnsureFile",
        "EnsureParentDir",
        "CollectPaths",
        "CollectFiles",
        "CollectDirs",
        "FilterPaths",
    },
    "rules": {
        "AnyParentNameIs",
        "HasSuffix",
        "IsAbsolutePath",
        "IsHidden",
        "IsRelativePath",
        "IsValidFilename",
        "IsWithin",
        "NameIs",
        "ParentNameIs",
        "StemIs",
        "IsDir",
        "IsEmptyDir",
        "IsEmptyFile",
        "IsFile",
        "IsPathReadable",
        "IsPathWritable",
        "IsSymlink",
        "PathExists",
    },
    "shared_api": {
        "to_path",
        "is_valid_suffix",
        "check_path",
        "build_path_rule_exception",
        "build_not_a_path_exception",
    },
}

# The names of the root that are the very objects of a sub-package.
ORIGINS: dict[str, str] = {"SimplibsPathError": "exceptions", "PathLike": "annotations", "normalize_path": "logic.transformers"}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(package.__all__) == EXPECTED


def test_no_name_is_listed_twice() -> None:
    assert len(package.__all__) == len(set(package.__all__))


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_every_public_name_exists(name: str) -> None:
    assert hasattr(package, name)


def test_a_star_import_brings_exactly_the_public_names() -> None:
    namespace: dict = {}
    exec(f"from simplibs.{PACKAGE_NAME} import *", namespace)
    namespace.pop("__builtins__")
    assert set(namespace) == EXPECTED


def test_nothing_else_is_public() -> None:
    # Besides the public names, the package shows only its own sub-packages.
    public = {name for name in dir(package) if not name.startswith("_")}
    assert public - set(package.__all__) <= SUBPACKAGES


@pytest.mark.parametrize("name", CALLABLES)
def test_the_functions_are_callable(name: str) -> None:
    assert callable(getattr(package, name))


@pytest.mark.parametrize("name", CLASSES)
def test_the_classes_are_classes(name: str) -> None:
    assert isinstance(getattr(package, name), type)


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


@pytest.mark.parametrize(("name", "origin"), sorted(ORIGINS.items()))
def test_a_root_name_is_the_very_object_of_its_sub_package(name: str, origin: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{origin}")
    assert getattr(package, name) is getattr(module, name), name


def test_the_package_is_marked_as_typed() -> None:
    assert (Path(package.__file__).parent / "py.typed").is_file()


# Add here, only where the library has them:
#   - the documented values of the root's constants
#   - names that must NOT be in the root (kept in a sub-package), asserted absent
#   - `__main__.py` exists, if the package can be run as a module
