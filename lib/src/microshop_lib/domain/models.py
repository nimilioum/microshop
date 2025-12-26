from datetime import datetime, UTC
from uuid import UUID

from pydantic import BaseModel, Field


class BaseDomainModel(BaseModel):
    id: UUID | None = Field(default=None)
    created_at: datetime | None = Field(default=None)
    updated_at: datetime | None = Field(default=None)