"""AI service that safely modifies SQL based on a user instruction.
For unit‑tests we avoid real OpenAI calls – if OPENAI_API_KEY is missing we simply return the original SQL.
"""
import os
from typing import Optional

import openai

from ..config import OPENAI_API_KEY

SYSTEM_PROMPT = (
    "You are a data‑engineer assistant. "
    "You will receive a SELECT‑SQL statement and a short instruction. "
    "Only modify WHERE, SELECT or GROUP BY clauses. "
    "Never add DROP/DELETE/INSERT/UPDATE/CREATE/ALTER. "
    "Return ONLY the final SQL string, no markdown."
)

class AIService:
    def __init__(self):
        self.api_key = OPENAI_API_KEY
        if self.api_key:
            openai.api_key = self.api_key

    def modify_sql(self, original_sql: str, instruction: str) -> str:
        if not self.api_key:
            # No key – fallback to no‑op (or very naive rule‑based handling)
            return original_sql
        # Call OpenAI – deterministic output
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            temperature=0,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"SQL:\n{original_sql}\nInstruction: {instruction}"},
            ],
        )
        return response["choices"][0]["message"]["content"].strip()
