from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    whatsapp_verify_token: str = "minha-senha-secreta-123"
    whatsapp_access_token: str = ""
    whatsapp_phone_number_id: str = ""


settings = Settings()