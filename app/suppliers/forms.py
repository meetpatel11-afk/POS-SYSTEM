from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email, Length, Optional


class SupplierForm(FlaskForm):
    name = StringField('Supplier Name', validators=[DataRequired(), Length(max=140)])
    phone = StringField('Phone', validators=[DataRequired(), Length(max=20)])
    email = StringField('Email', validators=[Optional(), Email(), Length(max=120)])
    address = TextAreaField('Address', validators=[Optional(), Length(max=255)])
    company = StringField('Company', validators=[Optional(), Length(max=120)])
    gst_number = StringField('GST Number', validators=[Optional(), Length(max=50)])
    credit_terms = StringField('Credit Terms', validators=[Optional(), Length(max=80)])
    submit = SubmitField('Save Supplier')
