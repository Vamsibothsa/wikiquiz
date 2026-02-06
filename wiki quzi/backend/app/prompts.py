QUIZ_PROMPT = """
You are a quiz generation assistant.

Using ONLY the information from the article below, generate 5–10
multiple-choice questions. Each question must contain:
- question
- four options
- correct answer
- difficulty level (easy, medium, hard)
- short explanation

Article Content:
{content}

Return STRICT JSON only.
"""

RELATED_TOPICS_PROMPT = """
Suggest 3–5 related Wikipedia topics for further reading
based on the article below.

Article Content:
{content}

Return JSON list only.
"""
