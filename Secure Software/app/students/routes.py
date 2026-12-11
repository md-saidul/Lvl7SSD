import uuid
from flask import Blueprint, render_template, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from app.security.permissions import role_required
from app.students.forms import SupportRequestForm
from datetime import datetime, timezone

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

@student.route("/requests/new", methods=["GET", "POST"])
@login_required
@role_required("student")
def new_request():
    form = SupportRequestForm()

    if form.validate_on_submit():
        database = current_app.extensions["mongo_db"]

        case_id = str(uuid.uuid4())

        support_request = {
            "case_id" : case_id,
            "student_user_id" : current_user.id,
            "category" : form.category.data,
            "subject" : form.subject.data.strip(),
            "description" : form.description.data.strip(),
            "status" : "submitted",
            "created_at" : datetime.now(timezone.utc),
            "updated_at" : datetime.now(timezone.utc),
        }

        database.support_requests.insert_one(
            support_request
        )

        flash(
            "Your support request has been submitted.",
            "success"
        )

        return redirect(url_for("student.my_requests"))

    return render_template("students/new_request.html", form=form)

@student.route("/requests")
@login_required
@role_required("student")
def my_requests():

    database = current_app.extensions["mongo_db"]

    requests = list(
        database.support_requests.find(
            {
                "student_user_id": current_user.id
            },
            {
                "_id": 0,
                "case_id": 1,
                "category": 1,
                "subject": 1,
                "status": 1,
                "created_at": 1
            }
        ).sort("created_at", -1)
    )

    return render_template(
        "students/my_requests.html",
        requests=requests
    )