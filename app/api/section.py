import uuid

from fastapi import APIRouter, HTTPException, status
from sqlalchemy import select

from app.api.deps import DBSession
from app.models.section import Section
from app.schemas.section import SectionCreate, SectionResponse, SectionUpdate

router = APIRouter(prefix="/sections", tags=["Sections"])


@router.get("/", response_model=list[SectionResponse])
async def get_sections(db: DBSession):
    result = await db.execute(select(Section).order_by(Section.key.asc()))
    return result.scalars().all()


@router.get("/{section_id}", response_model=SectionResponse)
async def get_section(section_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(Section).where(Section.id == section_id))
    section = result.scalar_one_or_none()

    if not section:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Section not found")

    return section


@router.post("/", response_model=SectionResponse, status_code=status.HTTP_201_CREATED)
async def create_section(data: SectionCreate, db: DBSession):
    section = Section(**data.model_dump())
    db.add(section)
    await db.commit()
    await db.refresh(section)
    return section


@router.patch("/{section_id}", response_model=SectionResponse)
async def update_section(section_id: uuid.UUID, data: SectionUpdate, db: DBSession):
    result = await db.execute(select(Section).where(Section.id == section_id))
    section = result.scalar_one_or_none()

    if not section:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Section not found")

    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(section, key, value)

    await db.commit()
    await db.refresh(section)
    return section


@router.delete("/{section_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_section(section_id: uuid.UUID, db: DBSession):
    result = await db.execute(select(Section).where(Section.id == section_id))
    section = result.scalar_one_or_none()

    if not section:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Section not found")

    await db.delete(section)
    await db.commit()
