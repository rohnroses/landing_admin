from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqladmin import Admin, ModelView

from app.api.landing import router as landing_router
from app.db.database import engine
from app.models import Image, Section, StatCard, CaseCard, CaseFeature, Partner, SocialNetwork

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await engine.dispose()


app = FastAPI(
    title="Landing Admin",
    description="Admin and public frontend for landing page content",
    version="1.0.0",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.include_router(landing_router)

admin = Admin(app, engine)

class ImageAdmin(ModelView, model=Image):
    column_list = [Image.id, Image.key, Image.link]


class SectionAdmin(ModelView, model=Section):
    column_list = [Section.id, Section.key, Section.tag, Section.heading]


class StatCardAdmin(ModelView, model=StatCard):
    column_list = [StatCard.id, StatCard.number, StatCard.description, StatCard.is_active]


class CaseCardAdmin(ModelView, model=CaseCard):
    column_list = [CaseCard.id, CaseCard.heading, CaseCard.project_type, CaseCard.is_active]


class CaseFeatureAdmin(ModelView, model=CaseFeature):
    column_list = [CaseFeature.id, CaseFeature.case_id, CaseFeature.text]


class PartnerAdmin(ModelView, model=Partner):
    column_list = [Partner.id, Partner.text, Partner.is_active]


class SocialNetworkAdmin(ModelView, model=SocialNetwork):
    column_list = [SocialNetwork.id, SocialNetwork.platform, SocialNetwork.label, SocialNetwork.url]


admin.add_view(ImageAdmin)
admin.add_view(SectionAdmin)
admin.add_view(StatCardAdmin)
admin.add_view(CaseCardAdmin)
admin.add_view(CaseFeatureAdmin)
admin.add_view(PartnerAdmin)
admin.add_view(SocialNetworkAdmin)


@app.get("/", include_in_schema=False)
async def frontend() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")
