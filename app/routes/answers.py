# app/routes/answers.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import Question, Answer, User
from ..extensions import db
from ..schemas import AnswerSchema

bp = Blueprint('answers', __name__)

@bp.route('/<int:qid>/answers', methods=['POST'])
@jwt_required()
def add_answer(qid):
    q = Question.query.get_or_404(qid)
    data = request.get_json() or {}
    body = data.get('body')
    if not body:
        return {'msg': 'body required'}, 400
    uid = get_jwt_identity()
    a = Answer(question_id=q.id, user_id=uid, body=body)
    db.session.add(a)
    db.session.commit()
    return AnswerSchema().dump(a), 201

@bp.route('/<int:aid>', methods=['PUT'])
@jwt_required()
def edit_answer(aid):
    a = Answer.query.get_or_404(aid)
    uid = get_jwt_identity()
    if a.user_id != uid:
        return {'msg': 'forbidden'}, 403
    data = request.get_json() or {}
    a.body = data.get('body', a.body)
    db.session.commit()
    return AnswerSchema().dump(a)

@bp.route('/<int:aid>/accept', methods=['POST'])
@jwt_required()
def accept_answer(aid):
    a = Answer.query.get_or_404(aid)
    q = a.question
    uid = get_jwt_identity()
    if q.user_id != uid:
        return {'msg': 'only question owner can accept'}, 403
    # unaccept other answers
    for ans in q.answers:
        ans.is_accepted = False
    a.is_accepted = True
    db.session.commit()
    return AnswerSchema().dump(a)
