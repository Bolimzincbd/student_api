from flask_restx import Api
from .auth import api as auth_ns
from .student import api as student_ns
authorizations = {
"BearerAuth": {
"type": "apiKey",
"in": "header",
"name": "Authorization",
"description": "Add: Bearer <JWT token>",
}
}
api = Api(
title="Student API",
version="1.0",
description="Student CRUD with authentication",
doc="/docs",
authorizations=authorizations,
security="BearerAuth",
)
api.add_namespace(auth_ns, path="/auth")
api.add_namespace(student_ns, path="/students")