# app.py
from flask import Flask, redirect, url_for
from config import Config

from routes.inventory_routes import inventory_bp
from routes.dashboard_routes import dashboard_bp


def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    # Register Blueprints
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(inventory_bp)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)