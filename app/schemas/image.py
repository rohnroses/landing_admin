from pydantic import BaseModel, ConfigDict, Field


class ImageBase(BaseModel):
    key: str = Field(min_length=1, max_length=500)
    link: str | None = Field(default=None, max_length=255)


class ImageCreate(ImageBase):
    pass


class ImageUpdate(BaseModel):
    key: str | None = Field(default=None, min_length=1, max_length=500)
    link: str | None = Field(default=None, max_length=255)


class ImageResponse(ImageBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
