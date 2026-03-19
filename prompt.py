def build_prompt(text:str)-> str:
    return f"""
Extract 5 relevant tags from the following text.

STRICT INSTRUCTIONS:
- Return ONLY valid JSON
- Do NOT include explanations
- Do NOT include text before or after JSON
- Format must be EXACTLY:
{{"tags": ["tag1", "tag2", "tag3", "tag4", "tag5"]}}

Rules:
- Tags must be lowercase
- Each tag should be 1–3 words
- No duplicates

Text:
{text}
"""