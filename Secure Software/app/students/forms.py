from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length

class SupportRequestForm(FlaskForm):
    category = SelectField(
        "Support Type",
        choices=[
            ("wellbeing", "Wellbeing Support"),
            ("academic", "Academic Support"),
            ("disability", "Disability Support"),
            ("financial", "Financial Support"),
            ("accommodation", "Accommodation Support"),
            ("other", "Other Support")
        ],
        validators=[DataRequired()]
    )

    subject = StringField(
        "Subject",
        validators=[
            DataRequired(),
            Length(min=5, max=200)
        ]
    )

    description = TextAreaField(
        "Describe your concern",
        validators=[
            DataRequired(),
            Length(min=10, max=5000)
        ]
    )

    submit = SubmitField("Submit Support Request")