from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    db_url : str
    jwt_key : str
    model_config = SettingsConfigDict(env_file=".env")
    email_id = SettingsConfigDict(env_file='.env')
    email_password = SettingsConfigDict(env_file='.env')


settings = Settings()