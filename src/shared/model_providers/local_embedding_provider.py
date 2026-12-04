from types import SimpleNamespace
from sentence_transformers import SentenceTransformer

class LocalEmbeddingProvider:
    """Local embedding provider using Sentence Transformers."""

    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embeddings(self, model: str, input: list[str] | str, **kwargs):
        texts = [input] if isinstance(input, str) else input

        vectors = self.model.encode(
            texts,
            convert_to_numpy=True,
            normalize_embeddings=False,
        )

        return SimpleNamespace(
            data=[
                SimpleNamespace(
                    embedding=vector.tolist()
                )
                for vector in vectors
            ]
        )

    def close(self):
        pass
