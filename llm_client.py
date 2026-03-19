import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.1-flash-lite-preview")

def generate_tags(prompt: str):
    response = model.generate_content(
        prompt,
        generation_config={
            "temperature":0.3
            }
    )
    
    content = response.text.strip()
    try:
        parsed=json.loads(content)
        return parsed["tags"] 
    except Exception as e:
        import re
        json_part = re.search(r'\{.*\}', content, re.DOTALL)
        if json_part:
            parsed = json.loads(json_part.group())
            return parsed["tags"]
        
        raise ValueError("Invalid JSON response from Gemini.")
    