# This file defines the database models for the application, including User, Role, and AuditLog.
from datetime import datetime, timezone
from app.extensions import db
from flask_login import UserMixin

# Stores the current UTC time for auditing purposes
def get_current_utc():
    return datetime.now(timezone.utc)

class Role(db.Model):
    # Creates a table named "roles"
    __tablename__ = "roles"

    # Primary key for the Role model
    id = db.Column(db.Integer, primary_key=True)

    # Name of the role, must be unique and cannot be null
    name = db.Column(db.String(30), unique=True, nullable=False)

    # Relationship with the User model
    users = db.relationship("User", back_populates="role")


class User(UserMixin, db.Model):
    # Creates a table named "users"
    __tablename__ = "users"

    # Primary key for the User model
    id = db.Column(db.Integer, primary_key=True)

    # Unique student ID for the user, cannot be null
    student_id = db.Column(db.String(30), unique=True, nullable=False)

    # Full name of the user, cannot be null
    full_name = db.Column(db.String(120), nullable=False)

    # Unique email address of the user, cannot be null and indexed for faster queries
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)

    # Hashed password of the user, cannot be null
    password_hash = db.Column(db.String(255), nullable=False)

    # Course of the student, cannot be null
    course = db.Column(db.String(120), nullable=False)

    # Foreign key linking to the Role model
    role_id = db.Column(db.Integer, db.ForeignKey("roles.id"), nullable=False)

    # Status of the user account, defaults to "active" and cannot be null
    account_status = db.Column(db.String(20), nullable=False, default="active")

    # Timestamp for when the user was created, defaults to the current UTC time and cannot be null
    created_at = db.Column(db.DateTime(timezone=True), nullable=False, default=get_current_utc)

    # Relationship with the Role model
    role = db.relationship("Role", back_populates="users")

    @property
    def is_active(self):
        return self.account_status == "active"

    def get_id(self):
        return str(self.id)

class AuditLog(db.Model):
    # Creates a table named "audit_logs"
    __tablename__ = "audit_logs"

    # Primary key for the AuditLog model
    id = db.Column(db.Integer, primary_key=True)

    # ID of the user who performed the action, cannot be null
    actor_user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)

    # Description of the action performed, cannot be null
    action = db.Column(db.String(255), nullable=False)

    # Type of resource affected by the action, cannot be null
    resource_type = db.Column(db.String(50), nullable=False)

    # ID of the resource affected by the action, cannot be null
    resource_id = db.Column(db.Integer, nullable=True)

    # Outcome of the action performed, cannot be null
    outcome = db.Column(db.String(30), nullable=False)

    # Timestamp for when the action was performed, defaults to the current UTC time and cannot be null
    timestamp = db.Column(db.DateTime(timezone=True), nullable=False, default=get_current_utc)