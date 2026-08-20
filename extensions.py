"""Flask extension instances.

Initialized here to avoid circular imports; wired to the app in
``create_app`` (app.py).
"""

from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
migrate = Migrate()