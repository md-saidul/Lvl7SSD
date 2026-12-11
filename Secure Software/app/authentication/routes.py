from datetime import datetime, timezone
from flask import (Blueprint, render_template, redirect, url_for, flash, session, current_app)
from flask_login import (login_user, logout_user, current_user, login_required)
from sqlalchemy import func, select
from app.extensions import db, bcrypt, limiter
from app.models import User, Role, AuditLog
from app.authentication.forms import (RegistrationForm, LoginForm)

auth = Blueprint("auth", __name__, url_prefix="/auth")


def record_audit(
        action, 
        outcome, 
        actor_id=None, 
        resource_type="authentication", 
        resource_id=None
):
    
    log = AuditLog(
        actor_user_id = actor_id, 
        action = action,
        resource_type = resource_type,
        resource_id = str(resource_id) if resource_id is not None else None, 
        outcome = outcome, 
        timestamp = datetime.now(timezone.utc)
    )

    db.session.add(log)

@auth.route("/register", methods=["GET", "POST"])
def register():
    # Takes authenticated users to their respective dashboards
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    form = RegistrationForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()
        student_id = form.student_id.data.strip()

        existing_email = db.session.scalar(
            select(User).where(
                func.lower(User.email) == email
            )
        )

        existing_student = db.session.scalar(
            select(User).where(
                User.student_id == student_id
            )
        )

        if existing_email or existing_student:
            flash(
                "Unable to create this account."
                "Check your details or contact support",
                "danger"
            )

            return render_template(
                "authentication/register.html",
                form = form
            )

        student_role = db.session.scalar(
            select(Role).where(
                Role.name == "student"
            )
        )

        if student_role is None:
            raise RuntimeError(
                "Student role is missing"
                "Run database initialisation"
            )

        password_hash = (
            bcrypt.generate_password_hash(
                form.password.data
            ).decode("utf-8")
        )

        new_user = User(
            full_name = form.full_name.data.strip(),
            student_id = student_id,
            email = email,
            course = form.course.data.strip(),
            password_hash = password_hash,
            role_id = student_role.id,
            account_status = "active"
        )

        try:
            db.session.add(new_user)
            db.session.flush()

            record = AuditLog(
                actor_user_id = new_user.id,
                action = "student_registration",
                resource_type = "user",
                resource_id = new_user.id,
                outcome = "success",
                timestamp = datetime.now(timezone.utc)
            )

            db.session.add(record)
            db.session.commit()

            flash(
                "Registration successful. Please log in",
                "success"
            )

            return redirect(url_for("auth.login"))

        except Exception:
            db.session.rollback()

            current_app.logger.exception("Student registration failed")

            flash(
                "Registration could not be completed. "
                "Please try again",
                "danger"
            )

    return render_template(
        "authentication/register.html",
        form = form
    )

@auth.route("/login", methods=["GET", "POST"])
@limiter.limit("5 per minute")
def login():
    # Takes authenticated users to their respective dashboards  
    if current_user.is_authenticated:
        return redirect(url_for("dashboard.index"))

    form = LoginForm()

    if form.validate_on_submit():
        email = form.email.data.strip().lower()

        user = db.session.scalar(
            select(User).where(
                func.lower(User.email) == email
            )
        )

        valid_credentials = (
            user is not None
            and user.is_active
            and bcrypt.check_password_hash(
                user.password_hash,
                form.password.data
            )
        )

        if valid_credentials:
            # Clear previous session state
            session.clear()

            login_user(user, remember=False, fresh=True)

            record_audit(
                action = "successful_login",
                outcome = "success",
                actor_id = user.id,
                resource_type="authentication"
            )

            flash(
                "Welcome back",
                "success"
            )

            return redirect(url_for("dashboard.index"))

        record_audit(
            action = "failed_login",
            outcome = "failure",
            resource_type="authentication"
        )

        flash(
            "Invalid email or password",
            "danger"
        )

    return render_template("authentication/login.html", form=form)


@auth.route("/logout", methods=["POST"])
def logout():
    if current_user.is_authenticated:
        user_id = current_user.id

        record_audit(
            action = "logout",
            outcome = "success",
            actor_id = user_id,
            resource_type="authenticaton"
        )

        logout_user()

        flash(
            "You have been logged out",
            "success"
        )

    return redirect(url_for("auth.login"))

@auth.route("/")
def home():
    if not current_user.is_authenticated:
        return redirect(url_for("auth.login"))

    return redirect(url_for("dashboard.index"))