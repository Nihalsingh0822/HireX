from dotenv import load_dotenv
import json
import os

import requests

load_dotenv()


def build_prompt(text):
    return f"""
You are an AI that analyzes job descriptions.

Step 1: Read and understand the full job description carefully.
Step 2: Create a short, crisp summary of what the role is about (2–3 lines max).
Step 3: Extract structured information.

Return ONLY valid JSON in the following format:

{{
  "summary": "",
  "requirements": [],
  "experience": "",
  "employment_type": "",
  "salary": ""
}}

Rules:
- "summary" should describe the role clearly in simple terms.
- "requirements" should include all key requirements such as skills, technologies, tools, qualifications, or anything important mentioned.
- Keep "requirements" as a list of short phrases (not long sentences).
- "experience" should mention years or range if available.
- "employment_type" must be one of: Full-time, Part-time, Internship, Contract (if not clear, return "").
- "salary" should be extracted only if explicitly mentioned, otherwise return "".
- If any field is missing, return an empty string "" or empty list [].

Job Description:
{text}
"""


def extract_ai(text):
    prompt = build_prompt(text)
    
    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        raise ValueError("API key not found. Check your .env file.")

    session = requests.Session()
    session.trust_env = False  # Ignore broken HTTP(S)_PROXY env values.

    response = session.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "job-ai-project"
        },
        json={
            "model": "openai/gpt-4o-mini",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0
        },
        timeout=30,
    )

    print("STATUS CODE:", response.status_code)
    print("RAW RESPONSE:", response.text)

    response.raise_for_status()

    content = response.json()["choices"][0]["message"]["content"]
    content = content.strip()
    if content.startswith("```"):
        content = content.strip("`")
        content = content.replace("json", "", 1).strip()

    try:
        return json.loads(content)
    except:
        return {
            "summary": "",
            "requirements": [],
            "experience": "",
            "employment_type": "",
            "salary": ""
        }
