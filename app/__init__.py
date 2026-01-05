from flask import Flask
from .config import DevConfig
from .extensions import db, bcrypt, jwt
from .api import api
def create_app(config_object=DevConfig):
app = Flask(__name__)
app.config.from_object(config_object)
db.init_app(app)
bcrypt.init_app(app)
jwt.init_app(app)
api.init_app(app)
with app.app_context():
from .models import User, Student
db.create_all()
return app
# The factory pattern is recommended for scalable Flask applications