import pytest
from langchain_core.messages import HumanMessage

pytestmark = pytest.mark.anyio


@pytest.mark.langsmith
async def test_agent_simple_passthrough(starter_graph_module) -> None:
    inputs = {"messages": [HumanMessage(content="some_val")]}
    res = await starter_graph_module.graph.ainvoke(inputs)
    assert res is not None
    assert res["messages"]
