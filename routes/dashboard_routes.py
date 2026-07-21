# dashboard_routes.py
from flask import Blueprint, render_template

dashboard_bp = Blueprint("dashboard", __name__, url_prefix="/")


@dashboard_bp.route("/")
def home():
    return render_template("dashboard/home.html")
