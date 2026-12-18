from pydantic import BaseModel, Field

from schemas.priority import Priority


class TodoBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=512, description="The name of the todo")
    description: str = Field(
        ...,
        min_length=3,
        max_length=512,
        description="The description of the todo",
    )
    priority: Priority = Field(default=Priority.LOW, description="The priority of the todo")


class Todo(TodoBase):
    id: int = Field(..., description="Unique identifier of the todo")


class TodoCreate(TodoBase):
    pass


class TodoPartialUpdate(BaseModel):
    name: str | None = Field(None, min_length=3, max_length=512, description="The name of the todo")
    description: str | None = Field(
        None,
        min_length=3,
        max_length=512,
        description="The description of the todo",
    )
    priority: Priority | None = Field(None, description="The priority of the todo")


class TodoFullUpdate(TodoBase):
    pass
