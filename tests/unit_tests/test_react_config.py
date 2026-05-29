"""Unit tests for ReAct-related settings."""

from __future__ import annotations

import pytest

from agent.config import Settings, reset_settings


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


def test_react_settings_defaults(test_settings: Settings) -> None:
    assert test_settings.REACT_MAX_ITERATIONS == 10
    assert test_settings.REACT_SYSTEM_PROMPT is None
    assert test_settings.REACT_MODEL_NAME is None


def test_react_optional_fields_empty_string_becomes_none() -> None:
    settings = Settings(
        LANGSMITH_API_KEY="ls-test",
        OPENAI_API_KEY="sk-test",
        OPENAI_BASE_URL="https://example.com/v1",
        OPENAI_MODEL_NAME="main-model",
        DATABASE_URL="postgresql://postgres:pass@localhost:5432/test",
        REACT_SYSTEM_PROMPT="  ",
        REACT_MODEL_NAME="",
    )

    assert settings.REACT_SYSTEM_PROMPT is None
    assert settings.REACT_MODEL_NAME is None
