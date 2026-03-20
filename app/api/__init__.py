from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.db.database import Base, engine



async def lifespan(app: FastAPI):
    yield
    await engine.dispose()

    
app = FastAPI(
    title="Montegroup landing admin",
    description="Admin panel for MonteGroup landing page",
    version="1.0.0",
    lifespan=lifespan,
)

