import importlib.util
import sys
import types
from pathlib import Path

import pytest

_PROJECT_ROOT = Path(__file__).resolve().parents[1]
_AGENT_DIR = _PROJECT_ROOT / "src/agent"
_STARTER_GRAPH_PATH = _AGENT_DIR / "grpah.starter.py"


def load_starter_graph_module():
    """Load starter graph as an ``agent`` sub-module."""
    if "agent" not in sys.modules:
        agent_pkg = types.ModuleType("agent")
        agent_pkg.__path__ = [str(_AGENT_DIR)]
        sys.modules["agent"] = agent_pkg

    mod_name = "agent.grpah_starter"
    spec = importlib.util.spec_from_file_location(mod_name, _STARTER_GRAPH_PATH)
    if spec is None or spec.loader is None:
        msg = f"Cannot load starter graph from {_STARTER_GRAPH_PATH}"
        raise ImportError(msg)
    module = importlib.util.module_from_spec(spec)
    module.__package__ = "agent"
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="session")
def starter_graph_module():
    return load_starter_graph_module()


@pytest.fixture(scope="session")
def react_graph_module():
    import agent.react as module

    return module
