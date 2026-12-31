from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    DATABASE_URL: str
    JWT_ALGORITHM: str
    SECRET_KEY: str
    PASSWORD_RESET_TOKEN_LIFE_MIN: int = 5

    ACCESS_TOKEN_LIFE_MIN: int = 15
    REFRESH_TOKEN_LIFE_MIN: int = 3600

    REDIS_URL: str
    AUTH_RATE_LIMIT_PM: int = 5
    UPLOAD_RATE_LIMIT_PH: int = 20

    SECRET_ACCESS_KEY_R2: str
    BUCKET_R2: str
    ACCESS_KEY_ID_R2: str
    ENDPOINT_R2: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()