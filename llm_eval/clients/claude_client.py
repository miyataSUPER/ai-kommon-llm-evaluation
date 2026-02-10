"""Anthropic Claude API client implementation."""

from __future__ import annotations

import os
import time

import anthropic

from llm_eval.clients.base_client import LlmResponse

MAX_TOKENS = 4096


class ClaudeClient:
    """Anthropic Claude API client conforming to BaseLlmClient protocol."""

    def __init__(
        self,
        model_id: str = "claude-sonnet-4-5-20250929",
        api_key: str | None = None,
    ) -> None:
        resolved_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not resolved_key:
            raise ValueError("ANTHROPIC_API_KEY environment variable is required")

        self._model_id = model_id
        self._client = anthropic.Anthropic(api_key=resolved_key)

    def get_model_name(self) -> str:
        return self._model_id

    def generate(self, prompt: str) -> LlmResponse:
        start = time.perf_counter()
        message = self._client.messages.create(
            model=self._model_id,
            max_tokens=MAX_TOKENS,
            messages=[{"role": "user", "content": prompt}],
        )
        elapsed_ms = (time.perf_counter() - start) * 1000.0

        text = message.content[0].text if message.content else ""

        return LlmResponse(
            text=text,
            input_tokens=message.usage.input_tokens,
            output_tokens=message.usage.output_tokens,
            latency_ms=elapsed_ms,
        )
