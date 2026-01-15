from fastapi import FastAPI
from app.core.config import settings
from app.database import Base, engine
from app.api.health import router as health_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

app.include_router(health_router)
