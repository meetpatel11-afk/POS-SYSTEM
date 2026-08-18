from flask_wtf import FlaskForm
from wtforms import StringField, DecimalField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, Optional


class CustomerForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(max=140)])
    phone = StringField('Phone', validators=[DataRequired(), Length(max=20)])
    email = StringField('Email', validators=[Optional(), Email(), Length(max=120)])
    address = TextAreaField('Address', validators=[Optional(), Length(max=255)])
    company = StringField('Company', validators=[Optional(), Length(max=120)])
    gst_number = StringField('GST Number', validators=[Optional(), Length(max=50)])
    credit_limit = DecimalField('Credit Limit', validators=[Optional()], default=0.0)
    submit = SubmitField('Save Customer')
