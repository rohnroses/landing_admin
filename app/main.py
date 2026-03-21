from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.api import image
from app.api.case_card import feature_router as case_feature_router
from app.api.case_card import router as case_card_router
from app.api.landing import router as landing_router
from app.api.partner import router as partner_router
from app.api.section import router as section_router
from app.api.social_network import router as social_network_router
from app.api.stat_card import router as stat_card_router
from app.db.database import engine



BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
ADMIN_DIR = STATIC_DIR / "admin"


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
app.include_router(image.router)
app.include_router(section_router)
app.include_router(stat_card_router)
app.include_router(case_card_router)
app.include_router(case_feature_router)
app.include_router(partner_router)
app.include_router(social_network_router)


@app.get("/", include_in_schema=False)
async def frontend() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/admin", include_in_schema=False)
@app.get("/admin/", include_in_schema=False)
async def admin_frontend() -> FileResponse:
    return FileResponse(ADMIN_DIR / "index.html")
