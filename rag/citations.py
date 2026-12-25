"""Validate citation identifiers, not legal entailment."""
def validate_citations(report, sources):
    valid = {s['id'] for s in sources}
    for k in ('claims', 'next_steps'):
        items = report.get(k, [])
        report[k] = [x for x in items if isinstance(x, dict) and isinstance(x.get('sources'), list) and x['sources'] and all((isinstance(i, str) and i in valid for i in x['sources']))] if isinstance(items, list) else []
    return report
