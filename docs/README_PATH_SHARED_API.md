# 🧰 `shared_api` — Helpers for Rule Authors

The pieces this library builds its own path rules from, for your rules and for other libraries of the family.

```python
from simplibs.path.shared_api import to_path, check_path, build_path_rule_exception
```

None of them is exported from `simplibs.path` itself.

## 🧭 Table of Contents

* [`to_path`](#to_path)
* [`check_path`](#check_path)
* [`is_valid_suffix`](#is_valid_suffix)
* [`build_path_rule_exception`](#build_path_rule_exception)
* [`build_not_a_path_exception`](#build_not_a_path_exception)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-shared_api--helpers-for-rule-authors)

---

### `to_path`

A candidate value as a `Path`, without touching the disk.

**Parameters:**

* `value` (*Any*): only a `str` or a `Path` can be a path.

**Returns:** (*Path | None*) the path with `~` expanded, or `None` for anything unusable.

**Raises:** nothing.

**Example usage:**

```python
to_path("src/a.py")        # -> Path("src/a.py")
to_path("   ")             # -> None
to_path(5)                 # -> None
```

**Under the hood:**

```python
def to_path(value: Any) -> Path | None:

    if not isinstance(value, (str, Path)):
        return None

    if isinstance(value, str) and not value.strip():
        return None

    if "\0" in str(value):
        return None

    try:
        return Path(value).expanduser()

    except (RuntimeError, OSError, ValueError):
        return None
```

[▲ Back to top](#-table-of-contents)

---

### `check_path`

Runs a filesystem check that answers `False` instead of raising.

**Parameters:**

* `value` (*Any*): the path candidate.
* `check` (*Callable[[Path], bool]*): for example `Path.is_file`.

**Returns:** (*bool*) the answer of `check`, or `False`.

**Raises:** nothing.

**Example usage:**

```python
check_path("missing.txt", Path.is_file)   # -> False
check_path(None, Path.is_file)            # -> False
```

**Under the hood:**

```python
def check_path(
    value: Any,
    check: Callable[[Path], bool],
) -> bool:

    path = to_path(value)
    if path is None:
        return False

    try:
        return bool(check(path))
    except (OSError, ValueError):
        return False
```

[▲ Back to top](#-table-of-contents)

---

### `is_valid_suffix`

Has the text the shape of a file suffix?

**Parameters:**

* `suffix` (*str*): the candidate.

**Returns:** (*bool*) `True` for `""` or a dot with at least one character and no separator.

**Raises:** nothing.

**Example usage:**

```python
is_valid_suffix(".tar.gz")   # -> True
is_valid_suffix("txt")       # -> False
```

**Under the hood:**

```python
def is_valid_suffix(suffix: str) -> bool:

    if suffix == "":
        return True

    return (
        len(suffix) > 1
        and suffix.startswith(".")
        and not any(char in suffix for char in ("/", "\\", "\0"))
    )
```

[▲ Back to top](#-table-of-contents)

---

### `build_path_rule_exception`

The failure card of a path rule, for a value that fails it and for a value that is no path.

**Parameters:**

* `error_name`, `expected`, `problem`, `how_to_fix` (*str*): the texts of the card.
* `value` (*Any*): the rejected value.
* `value_name`, `context` (*str | None*): as given to `build_exception`.
* `exception` (*type or tuple*): what the card wraps, `ValueError` by default.

**Returns:** (*Exception*) a `ValidationError`, not raised.

**Raises:** nothing.

**Example usage:**

```python
card = build_path_rule_exception(
    error_name="IS_MARKDOWN_ERROR", expected="a markdown file", value="a.txt",
    value_name=None, context=None,
    problem="The file is not markdown.", how_to_fix="Provide a .md file.",
)
card.error_name              # -> "IS_MARKDOWN_ERROR"
```

**Under the hood:**

```python
def build_path_rule_exception(
    *,
    error_name: str,
    expected: str,
    value: Any,
    value_name: str | None,
    context: str | None,
    problem: str,
    how_to_fix: str,
    exception: type[Exception] | tuple[type[Exception], ...] = ValueError,
) -> Exception:

    if to_path(value) is None:
        return build_not_a_path_exception(
            error_name=error_name,
            expected=expected,
            value=value,
            value_name=value_name,
            context=context,
            exception=tuple(
                parent for parent in (exception if isinstance(exception, tuple) else (exception,))
                if parent not in (TypeError, ValueError)
            ),
        )

    return ValidationError(
        error_name=error_name,
        label=value_name,
        expected=expected,
        value=value,
        problem=problem,
        context=context,
        how_to_fix=how_to_fix,
        exception=exception,
    )
```

[▲ Back to top](#-table-of-contents)

---

### `build_not_a_path_exception`

The card for a value that cannot be a path at all.

**Parameters:**

* `error_name`, `expected` (*str*): the texts of the card.
* `value` (*Any*): the rejected value.
* `value_name`, `context` (*str | None*): as given to `build_exception`.
* `exception` (*type or tuple*): extra parent classes, such as your library's marker.

**Returns:** (*Exception*) a `ValidationError` wrapping `TypeError`, or `ValueError` for a blank string.

**Raises:** nothing.

**Example usage:**

```python
card = build_not_a_path_exception(
    error_name="IS_MARKDOWN_ERROR", expected="a markdown file", value=5,
    value_name=None, context=None,
)
isinstance(card, TypeError)  # -> True
```

**Under the hood:**

```python
def build_not_a_path_exception(
    *,
    error_name: str,
    expected: str,
    value: Any,
    value_name: str | None,
    context: str | None,
    exception: tuple[type[Exception], ...] = (),
) -> Exception:

    if isinstance(value, (str, Path)):
        problem = f"Value {value!r} cannot be used as a path (it is blank or contains a null byte)."
        how_to_fix = "Provide a non-blank path without null bytes."
        exception_type = ValueError

    else:
        problem = f"Value {value!r} of type '{type(value).__name__}' is not a string or Path."
        how_to_fix = "Provide a path as a str or a Path object."
        exception_type = TypeError

    return ValidationError(
        error_name=error_name,
        label=value_name,
        expected=expected,
        value=value,
        problem=problem,
        context=context,
        how_to_fix=how_to_fix,
        exception=(*exception, exception_type),
    )
```

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

It raises nothing: the two `build_…` functions return a card, and the caller decides whether to raise it.

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../README.md#-shared_api--helpers-for-rule-authors)
