from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from datetime import datetime
from fastapi import HTTPException


from fastapi.staticfiles import StaticFiles
from pathlib import Path
from routers import cms_router

from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
BASE_DIR = Path(__file__).resolve().parent.parent

app.mount(
    "/published",
    StaticFiles(directory=BASE_DIR / "published"),
    name="published"
)

app.include_router(cms_router)