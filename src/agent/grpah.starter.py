"""Starter single-node graph.

Calls the shared LLM factory. Add more graphs as sibling modules under ``agent``.
"""

from __future__ import annotations

from typing import Annotated, Any

from langchain_core.messages import AnyMessage
from langgraph.graph import StateGraph
from langgraph.graph.message import add_messages
from typing_extensions import TypedDict

from agent.chat_model import get_chat_model


class State(TypedDict):
    """Graph state with append-only message history."""

    messages: Annotated[list[AnyMessage], add_messages]


async def call_model(state: State) -> dict[str, Any]:
    """Call the default LLM with the current message history."""
    llm = get_chat_model()
    response = await llm.ainvoke(state["messages"])
    return {"messages": [response]}


graph = (
    StateGraph(State)
    .add_node("call_model", call_model)
    .add_edge("__start__", "call_model")
    .compile(name="Starter Graph")
)
