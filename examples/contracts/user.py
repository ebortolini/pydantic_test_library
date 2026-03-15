from typing import List, Optional
from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str
    email: Optional[str] = None
    roles: List[str] = []
    
    #model_config = {"extra": "forbid"}