"""Seed data for development.

Only reference data (departments) is seeded in this phase. Larger or
sample datasets will be added in later phases as needed.
"""

from extensions import db
from models import Department

DEFAULT_DEPARTMENTS = [
    {
        "name": "Electricity",
        "department_code": "ELECT",
        "description": "Electricity supply, outages, billing and related services.",
        "contact_email": "electricity@example.gov.lk",
    },
    {
        "name": "Water Supply",
        "department_code": "WATER",
        "description": "Water supply, pipelines, water quality and related services.",
        "contact_email": "water@example.gov.lk",
    },
    {
        "name": "Public Transport",
        "department_code": "TRANSPORT",
        "description": "Buses, trains and other public transport services.",
        "contact_email": "transport@example.gov.lk",
    },
    {
        "name": "Consumer Affairs",
        "department_code": "CONSUMER",
        "description": "Consumer protection, pricing and trade related complaints.",
        "contact_email": "consumer@example.gov.lk",
    },
    {
        "name": "Municipal / Local Authority Services",
        "department_code": "MUNICIPAL",
        "description": "Local authority services such as waste, roads and licensing.",
        "contact_email": "municipal@example.gov.lk",
    },
]


def seed_departments():
    """Insert the default departments if they do not already exist."""
    for data in DEFAULT_DEPARTMENTS:
        existing = Department.query.filter_by(
            department_code=data["department_code"]
        ).first()
        if existing is None:
            db.session.add(Department(**data))
    db.session.commit()