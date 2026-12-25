
def build_query(case):

    if hasattr(case, "model_dump"):
        case = case.model_dump()

    if isinstance(case, str):
        return case

    if not isinstance(case, dict):
        raise TypeError("Unsupported case input type")

    title = case.get("title", "")
    problem = case.get(
        "problem",
        case.get("description", "")
    )
    document = case.get("reviewed_document", "")

    query = f"{title}\n{problem}"

    if document:
        query += f"\n{document[:1500]}"

    return query.strip()
