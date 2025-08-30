from typing import List, Optional
from pydantic import BaseModel

class RecipeCreate(BaseModel):
    title: str
    description: Optional[str] = None
    instructions: str
    ingredient_ids: List[int]

class RecipeUpdate(BaseModel):
    title: Optional[str]
    description: Optional[str]
    instructions: Optional[str]
    ingredient_ids: Optional[List[int]]  
