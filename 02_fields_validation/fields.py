from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class Cart(BaseModel):
    user_id: int
    items: List[str]
    quantity: List[str, int]

class BlogPost(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None
