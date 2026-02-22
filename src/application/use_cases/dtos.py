from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ProcessCreateInput(BaseModel):
    name: str


class ProcessOutput(BaseModel):
    id: UUID
    name: str
    status: str
    result: str | None

    model_config = ConfigDict(from_attributes=True)
