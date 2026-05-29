"""OpenAI-compatible chat model helpers backed by project settings."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from langchain_openai import ChatOpenAI

from agent.config import get_settings

if TYPE_CHECKING:
    from agent.config import Settings


def resolve_model_name(
    model: str | None = None,
    *,
    fallback: str | None = None,
    settings: Settings | None = None,
) -> str:
    """Resolve a model id with optional override and fallback chain.

    Priority: explicit ``model`` -> ``fallback`` -> ``OPENAI_MODEL_NAME``.
    """
    cfg = settings or get_settings()
    if model and model.strip():
        return model.strip()
    if fallback and fallback.strip():
        return fallback.strip()
    return cfg.OPENAI_MODEL_NAME


def get_chat_model(
    *,
    model: str | None = None,
    fallback: str | None = None,
    max_tokens: int | None = None,
    timeout: float | None = None,
    temperature: float | None = None,
    settings: Settings | None = None,
    **kwargs: Any,
) -> ChatOpenAI:
    """Build a ChatOpenAI client from ``.env`` / settings.

    Graphs should call this instead of constructing ``ChatOpenAI`` directly.
    Pass ``model`` to override the default ``OPENAI_MODEL_NAME``; use
    ``fallback`` when a feature-specific model env var may be empty.
    """
    cfg = settings or get_settings()
    model_name = resolve_model_name(model, fallback=fallback, settings=cfg)

    client_kwargs: dict[str, Any] = {
        "model": model_name,
        "api_key": cfg.OPENAI_API_KEY,
        "base_url": cfg.OPENAI_BASE_URL,
        **kwargs,
    }
    if max_tokens is not None:
        client_kwargs["max_tokens"] = max_tokens
    if timeout is not None:
        client_kwargs["timeout"] = timeout
    if temperature is not None:
        client_kwargs["temperature"] = temperature

    return ChatOpenAI(**client_kwargs)
