from pydantic import BaseModel, Field


class Task(BaseModel):
    agent: str = Field(description="Agent name")
    id: str = Field(description="Agent id")
    need: list[str] = Field(
        description="A list of agent ids which are the dependencies for this task"
    )
    assignment: str = Field(description="Concrete task description")


class Plan(BaseModel):
    tasks: list[Task] = Field(default_factory=list)


class Config(BaseModel):
    base_url: str
    api_key: str | None = None
    model: str
