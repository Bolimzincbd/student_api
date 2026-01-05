from ..extensions import db
class Student(db.Model):
id = db.Column(db.Integer, primary_key=True)
name = db.Column(db.String(150), nullable=False)
gender = db.Column(db.String(10), nullable=False)
yob = db.Column(db.Integer, nullable=False)