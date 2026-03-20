from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class PartnerBase(BaseModel):
    text: str | None = Field(default=None, max_length=255)
    sort_order: int = Field(default=0, ge=0)
    is_active: bool = True


class PartnerCreate(PartnerBase):
    pass


class PartnerUpdate(BaseModel):
    text: str | None = Field(default=None, max_length=255)
    sort_order: int | None = Field(default=None, ge=0)
    is_active: bool | None = None


class PartnerResponse(PartnerBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)
