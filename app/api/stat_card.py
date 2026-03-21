import uuid

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.api.deps import DBSession
from app.models.stat_card import StatCard
from app.schemas.stat_card import StatCardCreate, StatCardResponse, StatCardUpdate

router = APIRouter(prefix="/stat-cards", tags=["Stat Cards"])


@router.get("/", response_model=list[StatCardResponse])
async def get_stat_cards(db: DBSession):
    result = await db.execute(select(StatCard).order_by(StatCard.sort_order.asc(), StatCard.id.asc()))
    return result.scalars().all()


@router.get("/{stat_card_id}", response_model=StatCardResponse)
async def get_stat_card(stat_card_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(StatCard).where(StatCard.id == stat_card_id))
    stat_card = result.scalar_one_or_none()

    if not stat_card:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stat card not found")

    return stat_card


@router.post("/", response_model=StatCardResponse, status_code=status.HTTP_201_CREATED)
async def create_stat_card(data: StatCardCreate, db: DBSession):
    stat_card = StatCard(**data.model_dump())
    db.add(stat_card)
    await db.commit()
    await db.refresh(stat_card)
    return stat_card


@router.patch("/{stat_card_id}", response_model=StatCardResponse)
async def update_stat_card(stat_card_id: uuid.UUID, data: StatCardUpdate, db: DBSession):
    result = await db.execute(select(StatCard).where(StatCard.id == stat_card_id))
    stat_card = result.scalar_one_or_none()

    if not stat_card:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stat card not found")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(stat_card, key, value)

    await db.commit()
    await db.refresh(stat_card)
    return stat_card


@router.delete("/{stat_card_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_stat_card(stat_card_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(StatCard).where(StatCard.id == stat_card_id))
    stat_card = result.scalar_one_or_none()

    if not stat_card:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Stat card not found")

    await db.delete(stat_card)
    await db.commit()
