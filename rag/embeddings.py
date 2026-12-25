
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def embed(texts):
    return model.encode(
        texts,
        normalize_embeddings=True,
        batch_size=16
    ).tolist()


def embed_texts(texts):
    return embed(texts)


def embed_query(query):
    return embed(query)
