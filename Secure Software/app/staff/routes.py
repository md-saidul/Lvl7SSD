from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.security.permissions import role_required

# Adds /staff to the url if the user is a staff
staff = Blueprint(
    "staff",
    __name__,
    url_prefix="/staff"
)

# Only authenticated accounts can access the staff dashboard
@staff.route("/dashboard")
@login_required
@role_required("staff", "admin")
def dashboard():
    return render_template(
        "dashboards/staff.html",
        user = current_user
    )