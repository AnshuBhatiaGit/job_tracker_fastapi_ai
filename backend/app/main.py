from fastapi import FastAPI, Depends
from app.core.config import settings
from datetime import datetime 
from typing import Annotated
from app.db.session import get_db
from sqlalchemy import text

from sqlalchemy.ext.asyncio import AsyncSession

app = FastAPI(title=settings.app_name)

@app.get("/")
async def home():
    return {"message" : "Welcome to the Job Tarcker API"}

@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status" : "ok", "database":"ok"}

async def get_time():
    return datetime.now().strftime("%H:%M:%S")

# Demo routes , only for learning Depends
@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    # Get the current time as texxt, like 14:35:20
    return {"time":now}

@ app.get("/gretting")
async def greeting(now: Annotated[str, Depends(get_time)]):
    # The same line, copied again
    return {"message": f"Hello, it is {now}"}

"""
Dependency: time is dependency
Injection: fastapi is procviding the dependency to a function
"""
