
import json
import ollama

MODEL_NAME = "qwen2.5:3b"


def ask(system_prompt, user_prompt):

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            format="json",
            options={
                "temperature": 0.1,
                "num_ctx": 4096,
                "num_predict": 1024
            },
            keep_alive="0s"
        )

        content = response["message"]["content"]

        return json.loads(content)

    except Exception as e:
        raise RuntimeError(
            f"Ollama generation failed: {e}"
        ) from e
