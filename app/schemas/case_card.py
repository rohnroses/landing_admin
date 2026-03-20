from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class CaseFeatureBase(BaseModel):
    text: str | None = Field(default=None, max_length=255)
    sort_order: int = Field(default=0, ge=0)


class CaseFeatureCreate(CaseFeatureBase):
    pass


class CaseFeatureUpdate(BaseModel):
    text: str | None = Field(default=None, max_length=255)
    sort_order: int | None = Field(default=None, ge=0)


class CaseFeatureResponse(CaseFeatureBase):
    id: UUID
    case_id: UUID

    model_config = ConfigDict(from_attributes=True)


class CaseCardBase(BaseModel):
    image_url: str | None = Field(default=None, max_length=500)
    project_type: str | None = Field(default=None, max_length=50)
    logo_url: str | None = Field(default=None, max_length=500)
    logo_alt: str | None = Field(default=None, max_length=255)
    heading: str | None = Field(default=None, max_length=255)
    description: str | None = None
    link_text: str | None = Field(default=None, max_length=255)
    link_url: str | None = Field(default=None, max_length=500)
    sort_order: int = Field(default=0, ge=0)
    is_active: bool = True


class CaseCardCreate(CaseCardBase):
    features: list[CaseFeatureCreate] = Field(default_factory=list)


class CaseCardUpdate(BaseModel):
    image_url: str | None = Field(default=None, max_length=500)
    project_type: str | None = Field(default=None, max_length=50)
    logo_url: str | None = Field(default=None, max_length=500)
    logo_alt: str | None = Field(default=None, max_length=255)
    heading: str | None = Field(default=None, max_length=255)
    description: str | None = None
    link_text: str | None = Field(default=None, max_length=255)
    link_url: str | None = Field(default=None, max_length=500)
    sort_order: int | None = Field(default=None, ge=0)
    is_active: bool | None = None
    features: list[CaseFeatureUpdate] | None = None


class CaseCardResponse(CaseCardBase):
    id: UUID
    features: list[CaseFeatureResponse] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)
