"""Unit tests for the ReAct shell graph."""

from __future__ import annotations

from typing import Any

import pytest
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage

import agent.react_shell as react_shell_graph_module

pytestmark = pytest.mark.anyio


def _tool_call_message(
    command: str,
    *,
    call_id: str = "call_1",
) -> AIMessage:
    return AIMessage(
        content="",
        tool_calls=[
            {
                "name": "run_shell",
                "args": {"command": command},
                "id": call_id,
                "type": "tool_call",
            }
        ],
    )


class ScriptedLLM:
    """Fake tool-calling LLM that returns a fixed response sequence."""

    def __init__(self, responses: list[AIMessage]) -> None:
        self._responses = responses
        self._call_index = 0
        self.invocations: list[list[Any]] = []

    def bind_tools(self, tools: list[Any]) -> ScriptedLLM:
        return self

    async def ainvoke(self, messages: list[Any]) -> AIMessage:
        self.invocations.append(messages)
        response = self._responses[self._call_index]
        self._call_index += 1
        return response


def _patch_chat_model(
    monkeypatch: pytest.MonkeyPatch,
    responses: list[AIMessage],
) -> ScriptedLLM:
    llm = ScriptedLLM(responses)
    monkeypatch.setattr(
        react_shell_graph_module,
        "get_chat_model",
        lambda **_: llm,
    )
    return llm


def _patch_shell(monkeypatch: pytest.MonkeyPatch) -> list[str]:
    commands: list[str] = []

    def _execute(command: str, **_: Any) -> str:
        commands.append(command)
        return f"[mock] {command}"

    monkeypatch.setattr(
        "agent.shell_tool.execute_shell_command",
        _execute,
    )
    return commands


async def test_react_shell_graph_single_turn_without_tool_calls(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    llm = _patch_chat_model(
        monkeypatch,
        [AIMessage(content="direct answer")],
    )

    result = await react_shell_graph_module.graph.ainvoke(
        {"messages": [HumanMessage(content="hello")]}
    )

    assert result["messages"][-1].content == "direct answer"
    assert len(llm.invocations) == 1
    assert isinstance(llm.invocations[0][0], SystemMessage)


async def test_react_shell_graph_runs_shell_tool(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    _patch_chat_model(
        monkeypatch,
        [
            _tool_call_message("echo hi", call_id="call_1"),
            AIMessage(content="done"),
        ],
    )
    commands = _patch_shell(monkeypatch)

    result = await react_shell_graph_module.graph.ainvoke(
        {"messages": [HumanMessage(content="run echo hi")]}
    )

    assert commands == ["echo hi"]
    tool_messages = [m for m in result["messages"] if isinstance(m, ToolMessage)]
    assert tool_messages[0].content == "[mock] echo hi"
    assert result["messages"][-1].content == "done"
