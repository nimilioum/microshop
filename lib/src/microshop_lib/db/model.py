from datetime import datetime, timezone, UTC
from uuid import UUID, uuid4
from sqlmodel import SQLModel, Field

class BaseModel(SQLModel):
    id: UUID = Field(primary_key=True, default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))