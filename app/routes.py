from flask import render_template, url_for, flash, redirect
#methods is not something you import from flask but simply write it in methods=['GET', 'POST']
from app.forms import LoginForm, RegistrationForm
import email_validator
from app import app, db, bcrypt
from app.models import User, Post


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


@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html' , posts=posts)

@app.route('/login')
def login():
    form = LoginForm()
    if form.validate_on_submit():
        flash(f'You have been successfully logged in!', 'success')
        return redirect(url_for('home'))
    return render_template('login.html' , title='login', form=form)

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        hashed_pw = bcrypt.generate_password_hash(form.username.data).decode('utf-8') #decode -> to get it in 'string' form
        user = User(username=form.username.data, email=form.email.data, password=hashed_pw)
        db.session.add(user)
        db.session.commit()
        flash(f'Account created for { form.username.data }! Now you can log in', 'success')
        return redirect(url_for('login'))    
    return render_template('register.html' , title='register', form=form)        

@app.route('/about')
def about():
    return render_template('about.html', title='About')

