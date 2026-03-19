from fastapi import FastAPI
from .schemas import TagRequest, TagResponse
from .llm_client import generate_tags
from .prompt import build_prompt 

app = FastAPI()

@app.post("/tags/recommend", response_model=TagResponse)
def recommend_tags(request: TagRequest):
    prompt=build_prompt(request.text)
    tags=generate_tags(prompt)
    return  {"tags": tags}
