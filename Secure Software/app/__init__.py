# Creates the Flask application instance and configures it using the settings defined in the Config class.
from flask import Flask
from app.config import Config
from app.extensions import db


def create_app():

    app = Flask(
        __name__,
        instance_relative_config=True
    )

    app.config.from_object(Config)

    db.init_app(app)

    return app

