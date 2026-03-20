from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class SectionBase(BaseModel):
    key: str = Field(min_length=1, max_length=255)
    tag: str | None = Field(default=None, max_length=255)
    heading: str | None = Field(default=None, max_length=500)
    description: str | None = None


class SectionCreate(SectionBase):
    pass


class SectionUpdate(BaseModel):
    key: str | None = Field(default=None, min_length=1, max_length=255)
    tag: str | None = Field(default=None, max_length=255)
    heading: str | None = Field(default=None, max_length=500)
    description: str | None = None


class SectionResponse(SectionBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)
