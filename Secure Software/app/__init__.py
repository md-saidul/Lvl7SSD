# Creates the Flask application instance and configures it using the settings defined in the Config class.
import os
from flask import Flask, redirect, url_for
from app.config import Config
from app.models import User
from app.extensions import (db, login_manager, bcrypt, csrf, limiter)
from app.authentication.routes import auth
from app.dashboard.routes import dashboard
from app.students.routes import student
from app.staff.routes import staff
from app.admin.routes import admin


def create_app():

    app = Flask(
        __name__,
        instance_relative_config=True
    )

    app.config.from_object(Config)

    # Refuse to start without a real secret key
    if not app.config.get("SECRET_KEY"):
        raise RuntimeError(
            "SECRET_KEY must be configured in .env"
        )

    os.makedirs(app.instance_path, exist_ok=True)

    # Initialise extensions
    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)

    # Login configuration
    login_manager.login_view = "auth.login"
    login_manager.login_message = "Please log in to access this page"
    login_manager.login_message_category = "warning"
    login_manager.session_protection = "strong"

    # Load authenticated users
    @login_manager.user_loader
    def load_user(user_id):
        try:
            return db.session.get(User, int(user_id))
        except (ValueError, TypeError):
            return None

    # Registers authentication routes
    app.register_blueprint(auth)
    app.register_blueprint(dashboard)
    app.register_blueprint(student)
    app.register_blueprint(staff)
    app.register_blueprint(admin)

    @app.route("/")
    def index():
        return redirect(url_for('auth.home'))

    return app

