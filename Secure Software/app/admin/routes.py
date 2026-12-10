from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.security.permissions import role_required

# Adds /admin to the url if the user is a admin
admin = Blueprint(
    "admin",
    __name__,
    url_prefix="/admin"
)

# Only authenticated admin accounts can access the admin dashboard
@admin.route("/dashboard")
@login_required
@role_required("admin")
def dashboard():
    return render_template(
        "dashboards/admin.html",
        user = current_user
    )