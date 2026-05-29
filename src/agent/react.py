"""ReAct agent graph: explicit agent → tools loop."""

from __future__ import annotations

from typing import Annotated, Any

from langchain_core.messages import AnyMessage, SystemMessage
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from typing_extensions import TypedDict

from agent.a_txt_tool import REACT_TOOLS
from agent.chat_model import get_chat_model
from agent.config import get_settings

DEFAULT_REACT_SYSTEM_PROMPT = """你是一个能使用工具的助手。可查看 a.txt 中 a 的当前值，或在用户要求时将 a 加 1。
根据工具返回的观察结果继续推理；不要编造未执行过的操作结果。
若工具失败，向用户说明原因并给出可行建议。回答使用简体中文。"""


class ReactState(TypedDict):
    """Graph state with append-only message history."""

    messages: Annotated[list[AnyMessage], add_messages]


def _react_system_prompt() -> str:
    settings = get_settings()
    if settings.REACT_SYSTEM_PROMPT:
        return settings.REACT_SYSTEM_PROMPT
    return DEFAULT_REACT_SYSTEM_PROMPT


def _agent_input_messages(messages: list[AnyMessage]) -> list[AnyMessage]:
    if messages and isinstance(messages[0], SystemMessage):
        return messages
    return [SystemMessage(content=_react_system_prompt()), *messages]


async def agent(state: ReactState) -> dict[str, Any]:
    """Call the tool-bound LLM with the current message history."""
    settings = get_settings()
    llm = get_chat_model(model=settings.REACT_MODEL_NAME).bind_tools(REACT_TOOLS)
    response = await llm.ainvoke(_agent_input_messages(state["messages"]))
    return {"messages": [response]}


def _build_graph():
    settings = get_settings()
    compiled = (
        StateGraph(ReactState)
        .add_node("agent", agent)
        .add_node("tools", ToolNode(REACT_TOOLS))
        .add_edge("__start__", "agent")
        .add_conditional_edges(
            "agent",
            tools_condition,
            {"tools": "tools", "__end__": END},
        )
        .add_edge("tools", "agent")
        .compile(name="ReAct Graph")
    )
    return compiled.with_config({"recursion_limit": settings.REACT_MAX_ITERATIONS})


graph = _build_graph()
