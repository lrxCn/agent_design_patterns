"""Unit tests for chat model helpers."""

from __future__ import annotations

from typing import Any

import pytest

from agent.chat_model import get_chat_model, resolve_model_name
from agent.config import Settings, reset_settings, set_settings_override


@pytest.fixture
def test_settings() -> Settings:
    return Settings(
        LANGSMITH_API_KEY="ls-test",
        OPENAI_API_KEY="sk-test",
        OPENAI_BASE_URL="https://example.com/v1",
        OPENAI_MODEL_NAME="main-model",
        DATABASE_URL="postgresql://postgres:pass@localhost:5432/test",
    )


@pytest.fixture(autouse=True)
def _clear_settings_override() -> None:
    yield
    reset_settings()


def test_resolve_model_name_prefers_explicit_model(test_settings: Settings) -> None:
    assert resolve_model_name("custom-model", settings=test_settings) == "custom-model"


def test_resolve_model_name_uses_fallback_when_model_empty(
    test_settings: Settings,
) -> None:
    assert (
        resolve_model_name(None, fallback="fallback-model", settings=test_settings)
        == "fallback-model"
    )


def test_resolve_model_name_defaults_to_openai_model_name(
    test_settings: Settings,
) -> None:
    assert resolve_model_name(None, settings=test_settings) == "main-model"


def test_get_chat_model_uses_settings(
    test_settings: Settings,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, Any] = {}

    class FakeChatOpenAI:
        def __init__(self, **kwargs: Any) -> None:
            captured.update(kwargs)

    monkeypatch.setattr("agent.chat_model.ChatOpenAI", FakeChatOpenAI)
    set_settings_override(test_settings)

    get_chat_model(max_tokens=128, timeout=10.0, temperature=0.2)

    assert captured == {
        "model": "main-model",
        "api_key": "sk-test",
        "base_url": "https://example.com/v1",
        "max_tokens": 128,
        "timeout": 10.0,
        "temperature": 0.2,
    }


def test_get_chat_model_honors_model_override(
    test_settings: Settings,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    captured: dict[str, Any] = {}

    class FakeChatOpenAI:
        def __init__(self, **kwargs: Any) -> None:
            captured.update(kwargs)

    monkeypatch.setattr("agent.chat_model.ChatOpenAI", FakeChatOpenAI)
    set_settings_override(test_settings)

    get_chat_model(model="small-model")

    assert captured["model"] == "small-model"
