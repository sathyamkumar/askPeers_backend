# app/schemas.py
from .extensions import ma
from marshmallow import fields
from .models import User, Question, Answer, Tag

class UserSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = User
        load_instance = True
        exclude = ('password_hash',)

class TagSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Tag
        load_instance = True

class AnswerSchema(ma.SQLAlchemyAutoSchema):
    author = fields.Nested(UserSchema, only=('id','name','email','reputation'))
    class Meta:
        model = Answer
        load_instance = True

class QuestionSchema(ma.SQLAlchemyAutoSchema):
    author = fields.Nested(UserSchema, only=('id','name','reputation'))
    answers = fields.List(fields.Nested(AnswerSchema))
    tags = fields.List(fields.Nested(TagSchema))
    class Meta:
        model = Question
        load_instance = True
