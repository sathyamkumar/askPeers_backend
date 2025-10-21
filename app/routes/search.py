# app/routes/search.py
from flask import Blueprint, request, jsonify
from ..models import Question
from ..schemas import QuestionSchema

bp = Blueprint('search', __name__)

@bp.route('/', methods=['GET'])
def search():
    q = request.args.get('q')
    tag = request.args.get('tag')
    qs = Question.query
    if q:
        text = f"%{q}%"
        qs = qs.filter((Question.title.ilike(text)) | (Question.body.ilike(text)))
    if tag:
        qs = qs.join(Question.tags).filter_by(slug=tag)
    items = qs.order_by(Question.created_at.desc()).all()
    return QuestionSchema(many=True).dump(items)
