from flask_restx import Namespace, Resource, fields
from flask import request
from flask_jwt_extended import jwt_required
from ..extensions import db
from ..models.student import Student
api = Namespace('students', description='Student related operations')
student_model = api.model(
"Student", {
"id": fields.Integer,
"name": fields.String,
"gender": fields.String,
"yob": fields.Integer,
}
)
student_create_model = api.model(
"StudentCreate", {
"name": fields.String(required=True),
"gender": fields.String(required=True),
"yob": fields.Integer(required=True),
}
)
@api.route('/')
class StudentListResource(Resource):
@jwt_required()
@api.marshal_list_with(student_model)
def get(self):
"""List all students"""
students = Student.query.all()
return students
@jwt_required()
@api.expect(student_create_model)
@api.marshal_with(student_model, code=201)
def post(self):
"""Create a new student"""
data = request.get_json()
student = Student(
name = data['name'],
gender = data['gender'],
yob = data['yob']
)
db.session.add(student)
db.session.commit()
return student, 201
@api.route('/<int:id>')
class StudentResource(Resource):
@jwt_required()
@api.marshal_with(student_model)
def get(self, id):
"""Get a student by ID"""
student = Student.query.get_or_404(id)
return student
@jwt_required()
@api.expect(student_create_model)
@api.marshal_with(student_model)
def put(self, id):
"""Update a student by ID"""
data = request.get_json()
student = Student.query.get_or_404(id)
student.name = data['name']
student.gender = data['gender']
student.yob = data['yob']
db.session.commit()
return student
@jwt_required()
def delete(self, id):
"""Delete a student by ID"""
student = Student.query.get_or_404(id)
db.session.delete(student)
db.session.commit()