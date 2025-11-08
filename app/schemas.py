from pydantic import BaseModel
from typing import Optional


#base schema for a Todo item
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False


#Schema for creating a Todo item no id needed
class TodoCreate(TodoBase):
    pass

#schema for reading a Todo item including id
class Todo(TodoBase):
    id: int

    class Config:
        from_attributes = True