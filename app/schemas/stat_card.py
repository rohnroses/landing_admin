from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class StatCardBase(BaseModel):
    number: str | None = Field(default=None, max_length=50)
    description: str | None = Field(default=None, max_length=255)
    logo_url: str | None = Field(default=None, max_length=500)
    logo_alt: str | None = Field(default=None, max_length=255)
    sort_order: int = Field(default=0, ge=0)
    is_active: bool = True


class StatCardCreate(StatCardBase):
    pass


class StatCardUpdate(BaseModel):
    number: str | None = Field(default=None, max_length=50)
    description: str | None = Field(default=None, max_length=255)
    logo_url: str | None = Field(default=None, max_length=500)
    logo_alt: str | None = Field(default=None, max_length=255)
    sort_order: int | None = Field(default=None, ge=0)
    is_active: bool | None = None


class StatCardResponse(StatCardBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)
