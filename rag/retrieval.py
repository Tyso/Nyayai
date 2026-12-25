import numpy as np
from rag.embeddings import embed
from rag.vector_store import load_index


def retrieve(query, top_k=8):
    rows = load_index()
    vector = np.asarray(embed([query])[0])
    matrix = np.asarray([row['vector'] for row in rows])
    scores = matrix @ vector / (np.linalg.norm(matrix, axis=1) * max(np.linalg.norm(vector), 1e-9) + 1e-9)
    indices = np.argsort(scores)[-top_k:][::-1]
    return [{k: v for k, v in rows[i].items() if k != 'vector'} | {'id': f'S{n+1}'}
            for n, i in enumerate(indices)]
