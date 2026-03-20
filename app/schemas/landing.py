from pydantic import BaseModel, ConfigDict, Field

from app.schemas.case_card import CaseCardResponse
from app.schemas.image import ImageResponse
from app.schemas.partner import PartnerResponse
from app.schemas.section import SectionResponse
from app.schemas.social_network import SocialNetworkResponse
from app.schemas.stat_card import StatCardResponse


class LandingPageResponse(BaseModel):
    images: list[ImageResponse] = Field(default_factory=list)
    sections: list[SectionResponse] = Field(default_factory=list)
    stat_cards: list[StatCardResponse] = Field(default_factory=list)
    case_cards: list[CaseCardResponse] = Field(default_factory=list)
    partners: list[PartnerResponse] = Field(default_factory=list)
    social_networks: list[SocialNetworkResponse] = Field(default_factory=list)

    model_config = ConfigDict(from_attributes=True)
