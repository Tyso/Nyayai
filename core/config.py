"""Shared configuration."""
import os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
DB = os.getenv('DB_PATH', str(ROOT / 'workspace.db'))
INDEX = ROOT / 'legal/index.json'
EMBEDDING_MODEL = 'text-embedding-3-small'
