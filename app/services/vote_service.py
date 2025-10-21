# app/services/vote_service.py
from ..models import Vote
from ..extensions import db

def cast_vote(user_id, parent_type, parent_id, vote_type):
    if parent_type not in ('question', 'answer'):
        raise ValueError("invalid parent_type")
    if vote_type not in (1, -1):
        raise ValueError("invalid vote_type")
    existing = Vote.query.filter_by(user_id=user_id, parent_type=parent_type, parent_id=parent_id).first()
    if existing:
        existing.vote_type = vote_type
        db.session.commit()
        return existing, 'updated'
    v = Vote(user_id=user_id, parent_type=parent_type, parent_id=parent_id, vote_type=vote_type)
    db.session.add(v)
    db.session.commit()
    return v, 'created'

def remove_vote(vote_id, user_id):
    v = Vote.query.get_or_404(vote_id)
    if v.user_id != user_id:
        raise PermissionError("forbidden")
    db.session.delete(v)
    db.session.commit()
