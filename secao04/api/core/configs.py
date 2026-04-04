from pydantic import BaseSettings
from sqlalchemy.ext.declarative import declarative_base # type: ignore


class Settings(BaseSettings):
    """
    Configurações gerais usadas na aplicação
    """
    API_V1_STR: str = '/api/v1'
    DB_URL: str = "postgresql+asyncpg://geek:university@localhost:5432/faculdade"
    DBBaseModel = declarative_base()

    class config:
        case_sensitive = True



settings = Settings()
