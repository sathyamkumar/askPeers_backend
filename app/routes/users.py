# app/routes/users.py
from flask import Blueprint, jsonify
from ..models import User, Question, Answer
from ..schemas import UserSchema, QuestionSchema, AnswerSchema

bp = Blueprint('users_bp', __name__)

@bp.route('/<int:user_id>', methods=['GET'])
def get_profile(user_id):
    user = User.query.get_or_404(user_id)
    return UserSchema().dump(user)

@bp.route('/<int:user_id>/activity', methods=['GET'])
def activity(user_id):
    user = User.query.get_or_404(user_id)
    qs = Question.query.filter_by(user_id=user.id).all()
    ans = Answer.query.filter_by(user_id=user.id).all()
    return {
        'questions': QuestionSchema(many=True).dump(qs),
        'answers': AnswerSchema(many=True).dump(ans)
    }
