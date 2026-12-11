# Manages configuration settings for the Flask application, including secret keys and database URIs. 
# It loads environment variables from the .env file to keep sensitive information secure.
# This prevents hardcoding sensitive information in the codebase
import os
from dotenv import load_dotenv
from datetime import timedelta

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY")

    SQLALCHEMY_DATABASE_URI = os.getenv(
        "SQLALCHEMY_DATABASE_URI",
        "sqlite:///users.db"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    MONGODB_URI = os.getenv("MONGODB_URI")

    MONGODB_DATABASE = os.getenv(
        "MONGODB_DATABASE",
        "support_cases"
    )

    # Session Security
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"

    SESSION_COOKIE_SECURE = (
        os.getenv("COOKIE_SECURE", "false").lower() == "true"
    )

    # CSRF protection
    WTF_CSRF_ENABLED = True
    WTF_CSRF_TIME_LIMIT = 3600

    # Session lifetime
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)

    RATELIMIT_STORAGE_URI = os.getenv(
        "RATELIMIT_STORAGE_URI",
        "memory://"
    )