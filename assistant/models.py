from pydantic import BaseModel, Field
from typing import Literal


class UserQuery(BaseModel):
    question: str = Field(min_length=3)
    category: str = "General"


class TaskItem(BaseModel):
    id: int
    title: str = Field(min_length=1)
    completed: bool = False


class AgentDecision(BaseModel):
    action: Literal[
        "answer",
        "add_task",
        "list_tasks",
        "complete_task",
        "delete_task",
        "research"
    ]

    input: str = ""
    task_id: int | None = None