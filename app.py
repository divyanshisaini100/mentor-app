from flask import Flask, render_template, url_for, flash, redirect
#methods is not something you import from flask but simply write it in methods=['GET', 'POST']
from flask_sqlalchemy import SQLAlchemy
from forms import LoginForm, RegistrationForm
import email_validator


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


app = Flask(__name__)

app.config['SECRET_KEY']="kaho31y8r3uqfiahjsj344"
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///app.db"

db = SQLAlchemy(app) #db must be initialized after 'SQLALCHEMY_DATABASE_URI' because initializing would need the config settings -> mentioned in this CONNECTION STRING


from models import User, Post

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
        flash(f'Account created for { form.username.data }!', 'success')
        return redirect(url_for('home'))    
    return render_template('register.html' , title='register', form=form)        

@app.route('/about')
def about():
    return render_template('about.html', title='About')



# only needed when running with python directly
# debug=True does same as "set/export FLASK_DEBUG=1"
if __name__ == '__main__':
    app.run(debug=True, port=8000)
