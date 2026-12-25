
import json
from rag.pipeline import analyze_case


case = {
    "description": (
        "My mobile phone was stolen, and the police "
        "are refusing to register an FIR."
    )
}

try:
    result = analyze_case(case)

    print("\nRAG Pipeline Result:\n")

    print(json.dumps(
        result,
        indent=4,
        ensure_ascii=False
    ))

except Exception as e:
    print(f"Pipeline failed: {e}")
    raise
