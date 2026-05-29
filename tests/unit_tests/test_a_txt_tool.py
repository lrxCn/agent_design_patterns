"""Unit tests for a.txt tools."""

from __future__ import annotations

from pathlib import Path

import pytest

from agent.a_txt_tool import get_a_value, increment_a, increment_a_in_file, view_a


def test_get_a_value_reads_current_value(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "a.txt"
    file_path.write_text("a=5\n", encoding="utf-8")
    monkeypatch.setattr("agent.a_txt_tool._A_TXT_PATH", file_path)

    assert get_a_value() == "[ok] a=5"


def test_get_a_value_rejects_invalid_format(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "a.txt"
    file_path.write_text("b=1\n", encoding="utf-8")
    monkeypatch.setattr("agent.a_txt_tool._A_TXT_PATH", file_path)

    assert get_a_value() == "[error] cannot parse a= value in a.txt"


def test_increment_a_in_file_updates_value(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "a.txt"
    file_path.write_text("a=1\n", encoding="utf-8")
    monkeypatch.setattr("agent.a_txt_tool._A_TXT_PATH", file_path)

    result = increment_a_in_file()

    assert result == "[ok] a: 1 -> 2 (written to a.txt)"
    assert file_path.read_text(encoding="utf-8") == "a=2\n"


def test_increment_a_in_file_reuses_read_errors(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "a.txt"
    file_path.write_text("b=1\n", encoding="utf-8")
    monkeypatch.setattr("agent.a_txt_tool._A_TXT_PATH", file_path)

    assert increment_a_in_file() == "[error] cannot parse a= value in a.txt"


def test_view_a_tool_returns_current_value(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "a.txt"
    file_path.write_text("a=3\n", encoding="utf-8")
    monkeypatch.setattr("agent.a_txt_tool._A_TXT_PATH", file_path)

    assert view_a.invoke({}) == "[ok] a=3"


def test_increment_a_tool_invokes_file_logic(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    file_path = tmp_path / "a.txt"
    file_path.write_text("a=3\n", encoding="utf-8")
    monkeypatch.setattr("agent.a_txt_tool._A_TXT_PATH", file_path)

    output = increment_a.invoke({})

    assert output == "[ok] a: 3 -> 4 (written to a.txt)"
    assert file_path.read_text(encoding="utf-8") == "a=4\n"
