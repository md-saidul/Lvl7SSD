from flask_wtf import FlaskForm

from wtforms import (
    StringField,
    PasswordField,
    SubmitField
)

from wtforms.validators import (
    DataRequired,
    Email,
    Length,
    EqualTo,
    Regexp,
    ValidationError
)


def validate_password(form, field):

    password = field.data

    if len(password.encode("utf-8")) > 72:
        raise ValidationError(
            "Password must not exceed 72 UTF-8 bytes."
        )

    categories = [
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password)
    ]

    if sum(categories) < 3:
        raise ValidationError(
            "Use at least three character types: "
            "lowercase, uppercase, numbers and symbols."
        )


class RegistrationForm(FlaskForm):

    full_name = StringField(
        "Full name",
        validators=[
            DataRequired(),
            Length(min=2, max=120)
        ]
    )

    student_id = StringField(
        "Student ID",
        validators=[
            DataRequired(),
            Length(min=2, max=30),
            Regexp(
                r"^[A-Za-z0-9_-]+$",
                message="Invalid student ID format."
            )
        ]
    )

    email = StringField(
        "University email",
        validators=[
            DataRequired(),
            Email(),
            Length(max=150)
        ]
    )

    course = StringField(
        "Course",
        validators=[
            DataRequired(),
            Length(max=120)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(min=12, max=72),
            validate_password
        ]
    )

    confirm_password = PasswordField(
        "Confirm password",
        validators=[
            DataRequired(),
            EqualTo(
                "password",
                message="Passwords do not match."
            )
        ]
    )

    submit = SubmitField("Create account")


class LoginForm(FlaskForm):

    email = StringField(
        "Email address",
        validators=[
            DataRequired(),
            Email(),
            Length(max=150)
        ]
    )

    password = PasswordField(
        "Password",
        validators=[
            DataRequired(),
            Length(max=72)
        ]
    )

    submit = SubmitField("Log in")