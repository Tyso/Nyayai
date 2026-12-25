
from rag.retrieval import retrieve
import json

query = "What are the fundamental rights under Article 21?"

results = retrieve(query)

print(json.dumps(results, indent=4, ensure_ascii=False))
