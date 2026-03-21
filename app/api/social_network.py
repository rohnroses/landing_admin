import uuid

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.api.deps import DBSession
from app.models.social_network import SocialNetwork
from app.schemas.social_network import (
    SocialNetworkCreate,
    SocialNetworkResponse,
    SocialNetworkUpdate,
)

router = APIRouter(prefix="/social-networks", tags=["Social Networks"])


@router.get("/", response_model=list[SocialNetworkResponse])
async def get_social_networks(db: DBSession):
    result = await db.execute(
        select(SocialNetwork).order_by(SocialNetwork.sort_order.asc(), SocialNetwork.id.asc())
    )
    return result.scalars().all()


@router.get("/{social_network_id}", response_model=SocialNetworkResponse)
async def get_social_network(social_network_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(SocialNetwork).where(SocialNetwork.id == social_network_id))
    social_network = result.scalar_one_or_none()

    if not social_network:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Social network not found")

    return social_network


@router.post("/", response_model=SocialNetworkResponse, status_code=status.HTTP_201_CREATED)
async def create_social_network(data: SocialNetworkCreate, db: DBSession):
    social_network = SocialNetwork(**data.model_dump())
    db.add(social_network)
    await db.commit()
    await db.refresh(social_network)
    return social_network


@router.patch("/{social_network_id}", response_model=SocialNetworkResponse)
async def update_social_network(
    social_network_id: uuid.UUID,
    data: SocialNetworkUpdate,
    db: DBSession,
):
    result = await db.execute(select(SocialNetwork).where(SocialNetwork.id == social_network_id))
    social_network = result.scalar_one_or_none()

    if not social_network:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Social network not found")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(social_network, key, value)

    await db.commit()
    await db.refresh(social_network)
    return social_network


@router.delete("/{social_network_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_social_network(social_network_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(SocialNetwork).where(SocialNetwork.id == social_network_id))
    social_network = result.scalar_one_or_none()

    if not social_network:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Social network not found")

    await db.delete(social_network)
    await db.commit()
