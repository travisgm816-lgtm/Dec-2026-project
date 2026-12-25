import os

class Config:
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")

class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///dev.db")
    

class TestingConfig(Config):
    pass

class ProductionConfig(Config):
    pass