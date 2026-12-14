
# contains only the initializers -> of app and db

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager

app = Flask(__name__)

app.config['SECRET_KEY']="kaho31y8r3uqfiahjsj344"
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///app.db"

db = SQLAlchemy(app) #db must be initialized after 'SQLALCHEMY_DATABASE_URI' because initializing would need the config settings -> mentioned in this CONNECTION STRING
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)


from app.models import User, Post
from app import routes