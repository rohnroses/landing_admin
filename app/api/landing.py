from fastapi import APIRouter
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.api.deps import DBSession
from app.models import CaseCard, Image, Partner, Section, SocialNetwork, StatCard
from app.schemas import (
    CaseCardResponse,
    ImageResponse,
    LandingPageResponse,
    PartnerResponse,
    SectionResponse,
    SocialNetworkResponse,
    StatCardResponse,
)

router = APIRouter(prefix="/api/landing", tags=["Landing"])


@router.get("", response_model=LandingPageResponse)
async def get_landing_content(db: DBSession) -> LandingPageResponse:
    images_result = await db.execute(select(Image).order_by(Image.id.asc()))
    sections_result = await db.execute(select(Section).order_by(Section.key.asc()))
    stat_cards_result = await db.execute(
        select(StatCard).where(StatCard.is_active.is_(True)).order_by(StatCard.sort_order.asc())
    )
    case_cards_result = await db.execute(
        select(CaseCard)
        .where(CaseCard.is_active.is_(True))
        .options(selectinload(CaseCard.features))
        .order_by(CaseCard.sort_order.asc())
    )
    partners_result = await db.execute(
        select(Partner).where(Partner.is_active.is_(True)).order_by(Partner.sort_order.asc())
    )
    social_networks_result = await db.execute(
        select(SocialNetwork)
        .where(SocialNetwork.is_active.is_(True))
        .order_by(SocialNetwork.sort_order.asc())
    )

    return LandingPageResponse(
        images=[ImageResponse.model_validate(item) for item in images_result.scalars().all()],
        sections=[SectionResponse.model_validate(item) for item in sections_result.scalars().all()],
        stat_cards=[StatCardResponse.model_validate(item) for item in stat_cards_result.scalars().all()],
        case_cards=[CaseCardResponse.model_validate(item) for item in case_cards_result.scalars().all()],
        partners=[PartnerResponse.model_validate(item) for item in partners_result.scalars().all()],
        social_networks=[
            SocialNetworkResponse.model_validate(item)
            for item in social_networks_result.scalars().all()
        ],
    )
