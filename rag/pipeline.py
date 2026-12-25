import json
from rag.query import build_query
from rag.retrieval import retrieve
from rag.prompts import LEGAL_PROMPT
from rag.generation import ask
from rag.citations import validate_citations
from rag.evidence import normalize_evidence

def analyze_case(case):
    query = build_query(case)
    sources = retrieve(query)
    report = ask(LEGAL_PROMPT, json.dumps({'case': query, 'sources': sources}))
    report = normalize_evidence(validate_citations(report, sources))
    return {'analysis': report, 'sources': sources}
