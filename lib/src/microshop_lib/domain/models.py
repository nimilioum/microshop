from datetime import datetime, UTC
from uuid import UUID

from pydantic import BaseModel, Field


class BaseDomainModel(BaseModel):
    id: UUID | None
    created_at: datetime | None
    updated_at: datetime | None