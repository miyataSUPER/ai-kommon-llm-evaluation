"""OpenAI GPT API client implementation."""

from __future__ import annotations

import os
import time

import openai

from llm_eval.clients.base_client import LlmResponse


class OpenAIClient:
    """OpenAI GPT API client conforming to BaseLlmClient protocol."""

    def __init__(
        self,
        model_id: str = "gpt-4.1",
        api_key: str | None = None,
    ) -> None:
        resolved_key = api_key or os.environ.get("OPENAI_API_KEY")
        if not resolved_key:
            raise ValueError("OPENAI_API_KEY environment variable is required")

        self._model_id = model_id
        self._client = openai.OpenAI(api_key=resolved_key)

    def get_model_name(self) -> str:
        return self._model_id

    def generate(self, prompt: str) -> LlmResponse:
        start = time.perf_counter()
        response = self._client.chat.completions.create(
            model=self._model_id,
            messages=[{"role": "user", "content": prompt}],
        )
        elapsed_ms = (time.perf_counter() - start) * 1000.0

        choice = response.choices[0] if response.choices else None
        text = choice.message.content or "" if choice else ""

        usage = response.usage
        input_tokens = usage.prompt_tokens if usage else 0
        output_tokens = usage.completion_tokens if usage else 0

        return LlmResponse(
            text=text,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            latency_ms=elapsed_ms,
        )
