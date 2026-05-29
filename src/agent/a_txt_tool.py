"""Tools for reading and updating ``a`` in project ``a.txt``."""

from __future__ import annotations

import re
from pathlib import Path

from langchain_core.tools import tool

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_A_TXT_PATH = _PROJECT_ROOT / "a.txt"
_A_LINE_PATTERN = re.compile(r"^a\s*=\s*(-?\d+)\s*$")


def _read_a_value() -> int | str:
    """Return the current ``a`` value, or an error observation string."""
    if not _A_TXT_PATH.is_file():
        return "[error] file not found: a.txt"

    text = _A_TXT_PATH.read_text(encoding="utf-8")
    match = _A_LINE_PATTERN.match(text.strip())
    if match is None:
        return "[error] cannot parse a= value in a.txt"

    return int(match.group(1))


def get_a_value() -> str:
    """Return an observation with the current ``a`` value."""
    result = _read_a_value()
    if isinstance(result, str):
        return result
    return f"[ok] a={result}"


def increment_a_in_file() -> str:
    """Read ``a``, add 1, write back, and return an observation."""
    result = _read_a_value()
    if isinstance(result, str):
        return result

    old_value = result
    new_value = old_value + 1
    _A_TXT_PATH.write_text(f"a={new_value}\n", encoding="utf-8")
    return f"[ok] a: {old_value} -> {new_value} (written to a.txt)"


@tool
def view_a() -> str:
    """Read the current integer ``a`` from project root ``a.txt``."""
    return get_a_value()


@tool
def increment_a() -> str:
    """Increment the integer ``a`` in project root ``a.txt`` by 1 and persist it."""
    return increment_a_in_file()


REACT_TOOLS = [view_a, increment_a]
