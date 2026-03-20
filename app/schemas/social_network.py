from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class SocialNetworkBase(BaseModel):
    platform: str | None = Field(default=None, max_length=50)
    label: str | None = Field(default=None, max_length=100)
    url: str | None = Field(default=None, max_length=500)
    sort_order: int = Field(default=0, ge=0)
    is_active: bool = True


class SocialNetworkCreate(SocialNetworkBase):
    pass


class SocialNetworkUpdate(BaseModel):
    platform: str | None = Field(default=None, max_length=50)
    label: str | None = Field(default=None, max_length=100)
    url: str | None = Field(default=None, max_length=500)
    sort_order: int | None = Field(default=None, ge=0)
    is_active: bool | None = None


class SocialNetworkResponse(SocialNetworkBase):
    id: UUID

    model_config = ConfigDict(from_attributes=True)
