from typing import Any, Iterator, Mapping
from openai import OpenAI
from .base import ModelProvider


class OllamaProvider(ModelProvider):
    """Local LLM provider using Ollama's OpenAI-compatible API."""

    def __init__(
        self,
        base_url: str = "http://host.docker.internal:11434/v1",
    ):
        self.client = OpenAI(
            base_url=base_url,
            api_key="ollama",
        )

    def chat_completion(
        self,
        model: str,
        messages: list[Mapping[str, Any]],
        **kwargs: Any,
    ) -> Any:
        return self.client.chat.completions.create(
            model=model,
            messages=messages,
            **kwargs,
        )

    def chat_completion_stream(
        self,
        model: str,
        messages: list[Mapping[str, Any]],
        **kwargs: Any,
    ) -> Iterator[str]:
        kwargs = dict(kwargs)
        kwargs["stream"] = True

        stream = self.client.chat.completions.create(
            model=model,
            messages=messages,
            **kwargs,
        )

        for chunk in stream:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    yield delta

    def embeddings(
        self,
        model: str,
        input: list[str] | str,
        **kwargs: Any,
    ) -> Any:
        raise NotImplementedError(
            "OllamaProvider does not provide embeddings here. "
            "Use the local SentenceTransformer embedding provider."
        )

    def close(self) -> None:
        self.client.close()
