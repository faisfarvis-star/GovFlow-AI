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

    # Placeholder values for future phases (database, etc.).
    # DATABASE_URL = os.environ.get("DATABASE_URL", "mysql+pymysql://user:pass@localhost/govflow")