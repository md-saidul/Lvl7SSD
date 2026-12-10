from flask import Blueprint, redirect, url_for, abort
from flask_login import login_required, current_user



dashboard = Blueprint(
    "dashboard",
    __name__
)

# Only authenticated student accounts can access the student dashboard
@dashboard.route("/dashboard")
@login_required
def index():
    role = current_user.role.name

    # Links pages to role types for routing
    destinations = {
        "student": "student.dashboard",
        "staff" : "staff.dashboard",
        "admin" : "admin.dashboard"
    }

    endpoint = destinations.get(role)

    # Aborts if no role is identified
    if endpoint is None:
        abort(403)

    return redirect(url_for(endpoint))