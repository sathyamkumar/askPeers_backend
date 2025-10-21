# app/services/question_service.py
from ..models import Question, Tag, Answer, User
from ..extensions import db

def create_question(user_id, title, body, tag_names):
    q = Question(user_id=user_id, title=title, body=body)
    for name in (tag_names or []):
        slug = name.lower().strip().replace(' ', '-')
        tag = Tag.query.filter_by(slug=slug).first()
        if not tag:
            tag = Tag(name=name, slug=slug)
            db.session.add(tag)
        q.tags.append(tag)
    db.session.add(q)
    db.session.commit()
    return q

def get_questions(filters=None):
    qs = Question.query
    if not filters:
        filters = {}
    if 'tag' in filters:
        qs = qs.join(Question.tags).filter(Tag.slug == filters['tag'])
    if 'q' in filters:
        text = f"%{filters['q']}%"
        qs = qs.filter((Question.title.ilike(text)) | (Question.body.ilike(text)))
    if 'user_id' in filters:
        qs = qs.filter(Question.user_id == filters['user_id'])
    return qs.order_by(Question.created_at.desc()).all()

def get_question(qid):
    return Question.query.get_or_404(qid)

def update_question(qid, user, title=None, body=None):
    q = get_question(qid)
    if q.user_id != user.id and user.role != 'moderator':
        raise PermissionError("forbidden")
    if title:
        q.title = title
    if body:
        q.body = body
    db.session.commit()
    return q

def delete_question(qid, user):
    q = get_question(qid)
    if q.user_id != user.id and user.role != 'moderator':
        raise PermissionError("forbidden")
    db.session.delete(q)
    db.session.commit()
