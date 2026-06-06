from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
import psycopg
import random 
from app.api.main import api_router
from app.core.config import settings

app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        openapi_url=f"{settings.API_PREFIX}/openapi.json",
        docs_url=f"{settings.API_PREFIX}/docs",
        redoc_url=f"{settings.API_PREFIX}/redoc",
        # lifespan=lifespan,
    )

app.include_router(api_router, prefix=settings.API_PREFIX)