from typing import Optional
from pydantic import BaseModel



class Curso(BaseModel):
    id: Optional[int] = None
    title: str
    aulas: int
    hours: int

