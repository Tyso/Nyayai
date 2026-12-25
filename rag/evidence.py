"""Normalize optional evidence suggestions; never certify admissibility."""
def normalize_evidence(report):
    items = report.get('evidence', [])
    report['evidence'] = [item for item in items if isinstance(item, dict)
                          and isinstance(item.get('document'), str)
                          and isinstance(item.get('purpose'), str)] if isinstance(items, list) else []
    return report
