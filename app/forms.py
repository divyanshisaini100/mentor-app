# note when installing it's "flask-wtf" but when importing here "flask_wtf" (hyphen vs underscore) //wtforms comes inside flask-wtf
# also must install email_validator

from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField
from wtforms.validators import DataRequired, Length, EqualTo, Email, ValidationError
from app.models import User, Post


class RegistrationForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=2, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Sign Up')
    # why need (self, field) when self passes the whole form instance already!? -> 
    # REASON 1. it's a standard rule
    # REASON 2. self.field.data = field.data -> we can use the field name without "self." prefix
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if(user):
        # if(User.query.filter_by(username = username.data)): -> WRONG -> because even if no matching or Error-> .first() always returns Truthy 
        # -> correct way: first define user and then check if value is none or not;
            raise ValidationError('This username already exists') 
            #We don't "return" but "raise" validation or any validation errors in database
            # bcs return will simply RETURN even if ValidationError exists. It won't stop database from saving the duplicate. RAISE will stop the db from saving.

    def validate_email(self, email): 
        user = User.query.filter_by(email=email.data).first()
        if(user):
            raise ValidationError('This email already exists') 
    # These "def validate_email/username" are methods of the RegistrationForm class/blueprint 
    # an instance of it is formed when we do "form = RegistrationForm()" inside the routes
    # these methods are run automatically when we do "validate_on_submit()" -> no need to run separately
    # 'validate_<fieldname>(self, field)' is a naming convention

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('remember')
    submit = SubmitField('Sign In')    