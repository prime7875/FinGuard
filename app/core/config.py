from pydantic_settings import BaseSettings, SettingsConfigDict
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(pathname)s:%(lineno)d | %(message)s",
    force=True,
)

class Settings(BaseSettings):
    # database url
    DATABASE_URL: str

    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # App
    APP_NAME: str = "FinGuard"
    DEBUG: bool = False

    # ✅ Pydantic v2 config
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",   # 👈 ignores unwanted env vars (fixes your error)
    )

settings = Settings()
logger = logging.getLogger(__name__)
logger.info("Database URL loaded")



