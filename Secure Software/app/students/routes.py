from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.security.permissions import role_required

# Adds /student to the url if the user is a student
student = Blueprint(
    "student",
    __name__,
    url_prefix="/student"
)

# Only authenticated student accounts can access the student dashboard
@student.route("/dashboard")
@login_required
@role_required("student")
def dashboard():
    return render_template(
        "dashboards/student.html",
        user = current_user
    )