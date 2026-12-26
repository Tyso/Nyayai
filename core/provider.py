import os
from fastapi import HTTPException
from openai import OpenAI

def ai():
    if not os.getenv('OPENAI_API_KEY'):
        raise HTTPException(503, 'AI provider not configured')
    return OpenAI(timeout=60, max_retries=1)
