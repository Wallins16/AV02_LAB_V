from pydantic_settings import BaseSettings
class Settings(BaseSettings):
    JWT_SECRET:str="change-me"
    JWT_ALG:str="HS256"
    ACCESS_MIN:int=60
settings=Settings()
