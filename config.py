from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    salesforce_auth_secret: str

    class Config:
        env_file = ".env"

settings = Settings()