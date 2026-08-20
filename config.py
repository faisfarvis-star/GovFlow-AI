"""Application configuration.

Secrets and environment-specific values are read from environment
variables (optionally loaded from a local .env file). Never commit
real secrets to the repository - see .env.example.
"""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration used in all environments."""

    SECRET_KEY = os.environ.get("SECRET_KEY", "govflow-dev-secret-key-change-me")

    HOST = os.environ.get("HOST", "127.0.0.1")
    PORT = int(os.environ.get("PORT", 5000))
    DEBUG = os.environ.get("FLASK_DEBUG", "1") == "1"

    APP_NAME = "GovFlow AI"
    APP_TAGLINE = "Smart Public Complaint Routing and Tracking System for Sri Lanka"

    # Database - MySQL. A DATABASE_URL override allows local development
    # against a non-MySQL backend (e.g. sqlite) when convenient.
    DB_HOST = os.environ.get("DB_HOST", "127.0.0.1")
    DB_PORT = int(os.environ.get("DB_PORT", 3306))
    DB_NAME = os.environ.get("DB_NAME", "govflow")
    DB_USER = os.environ.get("DB_USER", "root")
    DB_PASSWORD = os.environ.get("DB_PASSWORD", "")

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        "DATABASE_URL",
        f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False