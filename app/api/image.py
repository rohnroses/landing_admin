from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.api.deps import DBSession
from app.models.image import Image
from app.schemas.image import ImageCreate, ImageResponse, ImageUpdate

router = APIRouter(prefix="/images", tags=["Images"])


@router.get("/", response_model=list[ImageResponse])
async def get_images(db: DBSession):
    result = await db.execute(select(Image).order_by(Image.id.asc()))
    images = result.scalars().all()
    return images


@router.get("/{image_id}", response_model=ImageResponse)
async def get_image(image_id: int, db: DBSession):
    result = await db.execute(select(Image).where(Image.id == image_id))
    image = result.scalar_one_or_none()

    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )

    return image


@router.post("/", response_model=ImageResponse, status_code=status.HTTP_201_CREATED)
async def add_image(data: ImageCreate, db: DBSession):
    new_image = Image(
        key=data.key,
        link=data.link,
    )

    db.add(new_image)
    await db.commit()
    await db.refresh(new_image)

    return new_image


@router.patch("/{image_id}", response_model=ImageResponse)
async def update_image(image_id: int, data: ImageUpdate, db: DBSession):
    result = await db.execute(select(Image).where(Image.id == image_id))
    image = result.scalar_one_or_none()

    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )

    update_data = data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(image, key, value)

    await db.commit()
    await db.refresh(image)

    return image


@router.delete("/{image_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_image(image_id: int, db: DBSession):
    result = await db.execute(select(Image).where(Image.id == image_id))
    image = result.scalar_one_or_none()

    if not image:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Image not found",
        )

    await db.delete(image)
    await db.commit()
