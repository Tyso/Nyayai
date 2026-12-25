import json
from fastapi import HTTPException
from core.config import INDEX

def load_index():
    if not INDEX.exists():
        raise HTTPException(503, 'Legal index missing. Ingest official PDFs first.')
    rows = json.loads(INDEX.read_text(encoding='utf-8'))
    if not rows:
        raise HTTPException(503, 'Legal index empty')
    return rows

def save_index(rows):
    INDEX.parent.mkdir(parents=True, exist_ok=True)
    temporary = INDEX.with_suffix('.tmp')
    temporary.write_text(json.dumps(rows), encoding='utf-8')
    temporary.replace(INDEX)
