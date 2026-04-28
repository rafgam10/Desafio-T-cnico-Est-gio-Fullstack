from pydantic import BaseModel, Field

class Task(BaseModel):
    id: int
    title: str = Field(..., min_length=3)
    description: str | None = None
    completed: bool = False
    