from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ProcessEntity(BaseModel):
    """
    Entidade de domínio para ProcessRecord.
    """

    model_config = ConfigDict(from_attributes=True)

    id: UUID | None = Field(default=None)
    name: str
    status: str = Field(default="PENDING")
    result: str | None = Field(default=None)
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)
