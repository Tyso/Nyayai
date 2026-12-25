"""Offline ingestion command: python ingest.py manifest.json."""
import json
import sys
from pathlib import Path
from rag.loader import load_pages
from rag.preprocessing import clean_text
from rag.chunking import chunk_pages
from rag.embeddings import embed
from rag.vector_store import save_index

def ingest(manifest):
    entries = json.loads(Path(manifest).read_text(encoding='utf-8'))
    pages = ({**page, 'text': clean_text(page['text'])} for page in load_pages(entries))
    rows = list(chunk_pages(pages))
    if not rows:
        raise ValueError('No searchable text')
    for start in range(0, len(rows), 64):
        batch = rows[start:start + 64]
        for row, vector in zip(batch, embed([row['text'] for row in batch])):
            row['vector'] = vector
    save_index(rows)
    print(f'Indexed {len(rows)} chunks')

if __name__ == '__main__':
    ingest(sys.argv[1])
