"""Google Gemini API client implementation."""

from __future__ import annotations

import os
import time

from google import genai

from llm_eval.clients.base_client import LlmResponse


class GeminiClient:
    """Google Gemini API client conforming to BaseLlmClient protocol."""

    def __init__(
        self,
        model_id: str = "gemini-2.5-flash-preview-05-20",
        api_key: str | None = None,
    ) -> None:
        resolved_key = api_key or os.environ.get("GEMINI_API_KEY")
        if not resolved_key:
            raise ValueError("GEMINI_API_KEY environment variable is required")

        self._model_id = model_id
        self._client = genai.Client(api_key=resolved_key)

    def get_model_name(self) -> str:
        return self._model_id

    def generate(self, prompt: str) -> LlmResponse:
        start = time.perf_counter()
        response = self._client.models.generate_content(
            model=self._model_id,
            contents=prompt,
        )
        elapsed_ms = (time.perf_counter() - start) * 1000.0

        text = response.text or ""
        usage = response.usage_metadata
        input_tokens = usage.prompt_token_count if usage else 0
        output_tokens = usage.candidates_token_count if usage else 0

        return LlmResponse(
            text=text,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            latency_ms=elapsed_ms,
        )
