from flask import render_template, url_for, flash, redirect
#methods is not something you import from flask but simply write it in methods=['GET', 'POST']
from app.forms import LoginForm, RegistrationForm
import email_validator
from app import app, db, bcrypt, login_manager
from app.models import User, Post
from flask_login import login_user, current_user #UNDERSTAND



 
posts = [
    {
        'author': 'Divyanshi Saini',
        'title': 'Blog post 1',
        'content': 'first blog content',
        'date': '29 Dec 2026'
    },
    {
        'author': 'Jane Doe',
        'title': 'Blog post 2',
        'content': 'second blog content',
        'date': '30 Dec 2026'
    }
]

# import sqlite3

# db = SQLAlchemy(app)

# def db_connection():
#     conn = None
#     try:
#         conn = sqlite3.connect("mentor_app.db")
#     except sqlite3.Erorr as e:
#         print(e)
#     return conn    

login_manager.login_view = 'login' #tells login_manager where to direct the UNauthenticated users

@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html' , posts=posts)

@app.route('/login', methods=['POST', 'GET'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user, remember=form.remember.data)
            # understand login_user 
            return redirect(url_for('home'))
        else:
            flash(f'Login Unsuccessful. Please check email and password', 'danger')
    return render_template('login.html' , title='login', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_pw = bcrypt.generate_password_hash(form.password.data).decode('utf-8') #decode -> to get it in 'string' form
        user = User(username=form.username.data, email=form.email.data, password=hashed_pw)
        db.session.add(user)
        db.session.commit()
        flash(f'Account created for { form.username.data }! Now you can log in', 'success')
        return redirect(url_for('login'))    
    return render_template('register.html' , title='register', form=form)        

@app.route('/about')
def about():
    return render_template('about.html', title='About')

