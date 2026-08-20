"""Flask CLI commands."""

import click
from flask.cli import with_appcontext

from seed import seed_departments


@click.command("seed")
@with_appcontext
def seed_command():
    """Seed initial reference data (departments)."""
    seed_departments()
    click.echo("Seeded initial reference data (departments).")