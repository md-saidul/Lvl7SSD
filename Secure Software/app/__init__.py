from flask import Flask
from dotenv import load_dotenv

from app.config import Config

def create_app():
    load_dotenv()

    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    @app.route("/")
    def index():
        return "Student Supprt App - Get Started"

    return app

