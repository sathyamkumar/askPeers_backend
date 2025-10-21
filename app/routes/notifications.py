# app/routes/notifications.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import Notification
from ..extensions import db

bp = Blueprint('notifications', __name__)

@bp.route('/', methods=['GET'])
@jwt_required()
def list_notifications():
    uid = get_jwt_identity()
    notes = Notification.query.filter_by(user_id=uid).order_by(Notification.created_at.desc()).all()
    out = [{'id': n.id, 'type': n.type, 'payload': n.payload, 'is_read': n.is_read, 'created_at': n.created_at.isoformat()} for n in notes]
    return jsonify(out)

@bp.route('/mark-read', methods=['POST'])
@jwt_required()
def mark_read():
    uid = get_jwt_identity()
    ids = (request.get_json() or {}).get('ids', [])
    Notification.query.filter(Notification.user_id==uid, Notification.id.in_(ids)).update({'is_read': True}, synchronize_session=False)
    db.session.commit()
    return {'msg': 'marked'}
