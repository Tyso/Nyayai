
from rag.generation import ask

system_prompt = """
You are an Indian legal information assistant.

Return a valid JSON object containing:
- answer
- relevant_article
- explanation

Do not invent legal provisions.
"""

user_prompt = """
What is Article 21 of the Indian Constitution?
"""

result = ask(system_prompt, user_prompt)

print(result)
