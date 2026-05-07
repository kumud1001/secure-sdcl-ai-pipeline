from openai import OpenAI
import os
import json


print("DEBUG KEY:", repr(os.getenv("OPENAI_API_KEY")))
print("KEY LENGTH:", len(os.getenv("OPENAI_API_KEY") or ""))

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_code(code: str):
    prompt = f"""
You are a security expert.

Analyze this code for vulnerabilities and return JSON:
- risk_level (LOW, MEDIUM, HIGH, CRITICAL)
- vulnerabilities (list)
- recommendation

CODE:
{code}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content