import os
from flask import Flask
from dotenv import load_dotenv
load_dotenv()

from gym_tracker.extensions import db, migrate
from config import DevelopmentConfig, TestingConfig, ProductionConfig

config_map = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
}

def create_app(config_name):
    app = Flask(__name__)
    config_class = config_map[config_name]
    app.config.from_object(config_class)
    
    db.init_app(app)
    migrate.init_app(app, db)
    from gym_tracker.main import bp
    app.register_blueprint(bp)
    return app
    
