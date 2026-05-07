# AI Interview Transcript Summarizer

## How to Run

1. Install dependencies:
pip install groq python-dotenv

2. Add API key in `.env`:
GROQ_API_KEY=your_key

3. Run:
python summarizer.py sample_transcript_assignment_1.txt

---

## Model Used
Groq API with llama-3.1-8b-instant

---

## Reflection

This assignment showed how prompt design significantly impacts output quality. Initially, the responses were generic and unstructured, but adding clear instructions and constraints improved the results.

One limitation is that the model can still produce slightly generic insights if the transcript lacks detail. With more time, I would explore multi-step prompting and validation checks to improve reliability.