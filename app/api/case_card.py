import uuid

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.api.deps import DBSession
from app.models.case_card import CaseCard, CaseFeature
from app.schemas.case_card import (
    CaseCardCreate,
    CaseCardResponse,
    CaseCardUpdate,
    CaseFeatureCreate,
    CaseFeatureResponse,
    CaseFeatureUpdate,
)

router = APIRouter(prefix="/case-cards", tags=["Case Cards"])
feature_router = APIRouter(prefix="/case-features", tags=["Case Features"])


def build_case_feature(case_id: uuid.UUID, feature_data: CaseFeatureCreate) -> CaseFeature:
    return CaseFeature(case_id=case_id, **feature_data.model_dump(exclude={"case_id"}))


@router.get("/", response_model=list[CaseCardResponse])
async def get_case_cards(db: DBSession):
    result = await db.execute(
        select(CaseCard)
        .options(selectinload(CaseCard.features))
        .order_by(CaseCard.sort_order.asc(), CaseCard.id.asc())
    )
    return result.scalars().all()


@router.get("/{case_card_id}", response_model=CaseCardResponse)
async def get_case_card(case_card_id: uuid.UUID, db: DBSession):
    result = await db.execute(
        select(CaseCard)
        .where(CaseCard.id == case_card_id)
        .options(selectinload(CaseCard.features))
    )
    case_card = result.scalar_one_or_none()

    if not case_card:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case card not found")

    return case_card


@router.post("/", response_model=CaseCardResponse, status_code=status.HTTP_201_CREATED)
async def create_case_card(data: CaseCardCreate, db: DBSession):
    payload = data.model_dump(exclude={"features"})
    case_card = CaseCard(**payload)
    db.add(case_card)
    await db.flush()

    for feature_data in data.features:
        db.add(build_case_feature(case_card.id, feature_data))

    await db.commit()
    result = await db.execute(
        select(CaseCard)
        .where(CaseCard.id == case_card.id)
        .options(selectinload(CaseCard.features))
    )
    return result.scalar_one()


@router.patch("/{case_card_id}", response_model=CaseCardResponse)
async def update_case_card(case_card_id: uuid.UUID, data: CaseCardUpdate, db: DBSession):
    result = await db.execute(
        select(CaseCard)
        .where(CaseCard.id == case_card_id)
        .options(selectinload(CaseCard.features))
    )
    case_card = result.scalar_one_or_none()

    if not case_card:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case card not found")

    update_data = data.model_dump(exclude_unset=True, exclude={"features"})
    for key, value in update_data.items():
        setattr(case_card, key, value)

    if data.features is not None:
        case_card.features.clear()
        await db.flush()

        for feature_data in data.features:
            feature_payload = feature_data.model_dump(exclude_unset=True)
            case_card.features.append(CaseFeature(case_id=case_card.id, **feature_payload))

    await db.commit()
    result = await db.execute(
        select(CaseCard)
        .where(CaseCard.id == case_card_id)
        .options(selectinload(CaseCard.features))
    )
    return result.scalar_one()


@router.delete("/{case_card_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_case_card(case_card_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(CaseCard).where(CaseCard.id == case_card_id))
    case_card = result.scalar_one_or_none()

    if not case_card:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case card not found")

    await db.delete(case_card)
    await db.commit()


@feature_router.get("/", response_model=list[CaseFeatureResponse])
async def get_case_features(db: DBSession):
    result = await db.execute(
        select(CaseFeature).order_by(CaseFeature.sort_order.asc(), CaseFeature.id.asc())
    )
    return result.scalars().all()


@feature_router.get("/{case_feature_id}", response_model=CaseFeatureResponse)
async def get_case_feature(case_feature_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(CaseFeature).where(CaseFeature.id == case_feature_id))
    case_feature = result.scalar_one_or_none()

    if not case_feature:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case feature not found")

    return case_feature


@feature_router.post("/", response_model=CaseFeatureResponse, status_code=status.HTTP_201_CREATED)
async def create_case_feature(data: CaseFeatureCreate, db: DBSession):
    case_exists = await db.execute(select(CaseCard.id).where(CaseCard.id == data.case_id))
    if not case_exists.scalar_one_or_none():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case card not found")

    case_feature = CaseFeature(**data.model_dump())
    db.add(case_feature)
    await db.commit()
    await db.refresh(case_feature)
    return case_feature


@feature_router.patch("/{case_feature_id}", response_model=CaseFeatureResponse)
async def update_case_feature(case_feature_id: uuid.UUID, data: CaseFeatureUpdate, db: DBSession):
    result = await db.execute(select(CaseFeature).where(CaseFeature.id == case_feature_id))
    case_feature = result.scalar_one_or_none()

    if not case_feature:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case feature not found")

    update_data = data.model_dump(exclude_unset=True)
    new_case_id = update_data.get("case_id")
    if new_case_id is not None:
        case_exists = await db.execute(select(CaseCard.id).where(CaseCard.id == new_case_id))
        if not case_exists.scalar_one_or_none():
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case card not found")

    for key, value in update_data.items():
        setattr(case_feature, key, value)

    await db.commit()
    await db.refresh(case_feature)
    return case_feature


@feature_router.delete("/{case_feature_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_case_feature(case_feature_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(CaseFeature).where(CaseFeature.id == case_feature_id))
    case_feature = result.scalar_one_or_none()

    if not case_feature:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Case feature not found")

    await db.delete(case_feature)
    await db.commit()
