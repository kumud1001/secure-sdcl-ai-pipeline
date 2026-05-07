from openai import OpenAI
import os

from dotenv import load_dotenv


load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def analyze_security(code):
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a SOC cybersecurity analyst."},
            {"role": "user", "content": f"Analyze vulnerabilities:\n{code}"}
        ]
    )

    return response.choices[0].message.content