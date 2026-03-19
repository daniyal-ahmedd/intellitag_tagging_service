from pydantic import BaseModel
from typing import List

class TagRequest(BaseModel):
    text: str
    
class TagResponse(BaseModel):
    tags: List[str]