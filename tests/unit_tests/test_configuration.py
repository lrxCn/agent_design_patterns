from langgraph.pregel import Pregel


def test_placeholder(starter_graph_module) -> None:
    assert isinstance(starter_graph_module.graph, Pregel)
