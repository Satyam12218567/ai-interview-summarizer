import os
import sys
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Read transcript file
def read_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# Summarize function
def summarize(text):
    prompt = f"""
You are an expert interviewer analyzing a candidate interview transcript.

Instructions:
- Be specific (no generic answers)
- Mention strengths AND weaknesses
- Use only information from the transcript
- Do NOT create separate sections like "Strengths" or "Weaknesses"
- Include strengths and concerns within the summary paragraph

Return in this EXACT format:

1. Topics Covered:
- 4–7 clear bullet points

2. Profile:
- Role + 2 line justification

3. Candidate Summary:
- 3–6 sentences including background, strengths, concerns, and overall impression

Transcript:
{text}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

# Main run
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python summarizer.py <file_name>")
        sys.exit(1)

    file = sys.argv[1]
    text = read_file(file)
    result = summarize(text)

    print("\n===== RESULT =====\n")
    print(result)