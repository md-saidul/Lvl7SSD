# Staff and admins make their accounts from here
import getpass
import re
from sqlalchemy import func, select
from app import create_app
from app.extensions import db, bcrypt
from app.models import User, Role, AuditLog

app = create_app()

def valid_password(password):
    categories = [
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password)
    ]

    return (
        len(password) >= 12
        and len(password.encode("utf-8")) <= 72
        and sum(categories) >= 3
    )

def create_staff_account():
    with app.app_context():
        print("\nCreate a staff account")

        full_name = input("Full name: ").strip()
        email = input("Email adress: ").strip().lower()

        role_name = input("Role (staff or admin): ").strip().lower()

        if not full_name or len(full_name) > 120:
            print("Invalid full name.")
            return

        if (
            len(email) > 150
            or not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email)
        ):
            print("Invalid email address!")
            return

        if role_name not in ["staff", "admin"]:
            print("Only staff and admin account are allowed.")
            return

        existing_user = db.session.scalar(
            select(User).where(
                func.lower(User.email) == email
            )
        )

        if existing_user:
            print("You already have an account")
            return

        role = db.session.scalar(
            select(Role).where(
                Role.name == role_name
            )
        )

        if role is None:
            print("Role not found.")
            return

        password = getpass.getpass("Enter password: ")
        confirmation = getpass.getpass("Confirm password: ")

        if password != confirmation:
            print("Passwords do not match")
            return

        if not valid_password(password):
            print(
                "Password must contain at least 12 characters, "
                "three character types and no more than 72 UTF-8 bytes."
            )
            return

        try:
            new_user = User(
                full_name = full_name,
                email = email,
                password_hash = bcrypt.generate_password_hash(
                    password
                ).decode("utf-8"),
                role_id = role.id,
                account_status = "active"
            )

            db.session.add(new_user)
            db.session.flush()

            db.session.add(
                AuditLog(
                    actor_user_id = None,
                    action = "Staff account creation",
                    resource_type = "user",
                    resource_id = new_user.id,
                    outcome = "success"
                )
            )

            db.session.commit()

            print(f"\n{role_name.title()} account created successfully")

        except Exception:
            db.session.rollback()

            print("Account creation failed")

if __name__ == "__main__":
    create_staff_account()