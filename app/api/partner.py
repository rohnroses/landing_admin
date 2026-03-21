import uuid

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.api.deps import DBSession
from app.models.partner import Partner
from app.schemas.partner import PartnerCreate, PartnerResponse, PartnerUpdate

router = APIRouter(prefix="/partners", tags=["Partners"])


@router.get("/", response_model=list[PartnerResponse])
async def get_partners(db: DBSession):
    result = await db.execute(select(Partner).order_by(Partner.sort_order.asc(), Partner.id.asc()))
    return result.scalars().all()


@router.get("/{partner_id}", response_model=PartnerResponse)
async def get_partner(partner_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()

    if not partner:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Partner not found")

    return partner


@router.post("/", response_model=PartnerResponse, status_code=status.HTTP_201_CREATED)
async def create_partner(data: PartnerCreate, db: DBSession):
    partner = Partner(**data.model_dump())
    db.add(partner)
    await db.commit()
    await db.refresh(partner)
    return partner


@router.patch("/{partner_id}", response_model=PartnerResponse)
async def update_partner(partner_id: uuid.UUID, data: PartnerUpdate, db: DBSession):
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()

    if not partner:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Partner not found")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(partner, key, value)

    await db.commit()
    await db.refresh(partner)
    return partner


@router.delete("/{partner_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_partner(partner_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(Partner).where(Partner.id == partner_id))
    partner = result.scalar_one_or_none()

    if not partner:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Partner not found")

    await db.delete(partner)
    await db.commit()
