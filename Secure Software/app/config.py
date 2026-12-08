# Manages configuration settings for the Flask application, including secret keys and database URIs. 
# It loads environment variables from the .env file to keep sensitive information secure.
# This prevents hardcoding sensitive information in the codebase
import os
from dotenv import load_dotenv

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