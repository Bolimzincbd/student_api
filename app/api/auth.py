from flask_restx import Namespace, Resource, fields
from flask import request
from flask_jwt_extended import create_access_token
from ..extensions import db, bcrypt
from ..models.user import User
api = Namespace('auth', description='Authentication related operations')
user_register_model = api.model(
"UserRegister",{
"username": fields.String(required=True),
"password": fields.String(required=True),
}
)
user_login_model = api.model(
"UserLogin",{
"username": fields.String(required=True),
"password": fields.String(required=True),
}
)
token_model = api.model(
"Token", {
"access_token": fields.String(),
}
)
@api.route('/register')
class UserRegisterResource(Resource):
@api.expect(user_register_model)
@api.marshal_with(user_register_model, code=201)
def post(self):
data = request.get_json()
if User.query.filter_by(username=data['username']).first():
api.abort(400, "Username already exists")
new_user = User(username=data['username'])
new_user.set_password(data['password'])
db.session.add(new_user)
db.session.commit()
return new_user, 201
@api.route('/login')
class UserLoginResource(Resource):
@api.expect(user_login_model)
@api.marshal_with(token_model)
def post(self):
data = request.get_json()
user = User.query.filter_by(username=data['username']).first()
if user and user.check_password(data['password']):
access_token = create_access_token(identity=str(user.id))
return {"access_token": access_token}, 200
api.abort(401, "Invalid username or password")
# JWT‑based auth like this is a common approach with Flask‑RESTX and
Flask‑JWT‑Extended