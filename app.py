"""GovFlow AI - Application entry point.

Smart Public Complaint Routing and Tracking System for Sri Lanka.

Run with:
    python app.py
or (Flask CLI):
    flask --app app run
"""

from flask import Flask, render_template

from config import Config


def create_app(config_class=Config):
    """Application factory. Keeps the app easy to extend with
    blueprints, extensions and routes as the project grows."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    @app.route("/")
    def index():
        return render_template("index.html")

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host=app.config.get("HOST", "127.0.0.1"),
        port=app.config.get("PORT", 5000),
        debug=app.config.get("DEBUG", False),
    )