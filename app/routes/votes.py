# app/routes/votes.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..services.vote_service import cast_vote, remove_vote

bp = Blueprint('votes', __name__)

@bp.route('/', methods=['POST'])
@jwt_required()
def vote():
    data = request.get_json() or {}
    parent_type = data.get('parent_type')
    parent_id = data.get('parent_id')
    vote_type = data.get('vote_type')
    uid = get_jwt_identity()
    try:
        v, status = cast_vote(uid, parent_type, parent_id, vote_type)
    except ValueError as e:
        return {'msg': str(e)}, 400
    return {'msg': status, 'id': v.id}

@bp.route('/<int:vid>', methods=['DELETE'])
@jwt_required()
def unvote(vid):
    uid = get_jwt_identity()
    try:
        remove_vote(vid, uid)
    except PermissionError:
        return {'msg': 'forbidden'}, 403
    return {'msg': 'removed'}
