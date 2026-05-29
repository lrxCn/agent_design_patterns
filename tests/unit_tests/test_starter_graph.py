"""Unit tests for the starter graph."""

from __future__ import annotations

from typing import Any

import pytest
from langchain_core.messages import AIMessage, HumanMessage

pytestmark = pytest.mark.anyio


async def test_starter_graph_calls_llm(
    starter_graph_module,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class FakeLLM:
        async def ainvoke(self, messages: list[Any]) -> AIMessage:
            assert messages[-1].content == "hello"
            return AIMessage(content="llm reply")

    monkeypatch.setattr(
        starter_graph_module,
        "get_chat_model",
        lambda **_: FakeLLM(),
    )

    result = await starter_graph_module.graph.ainvoke(
        {"messages": [HumanMessage(content="hello")]}
    )
    assert result["messages"][-1].content == "llm reply"
