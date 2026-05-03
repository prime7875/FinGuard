from fastapi import FastAPI
from app.core.config import logger, settings
from app.db.init_db import init_db
from app.api.v1.router import router

app = FastAPI(title=settings.APP_NAME, debug=settings.DEBUG)
app.include_router(router, prefix="/api/v1")


@app.on_event("startup")
def startup_log() -> None:
    init_db()
    logger.info("%s started (debug=%s)", settings.APP_NAME, settings.DEBUG)

@app.get("/")
def health():
    return {"status":"ok"}