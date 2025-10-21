# app/routes/auth.py
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from ..services.auth_service import create_user, authenticate
from ..extensions import db
from ..models import User
from ..schemas import UserSchema

bp = Blueprint('auth', __name__)

@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json() or {}
    email = data.get('email')
    password = data.get('password')
    name = data.get('name')
    if not email or not password:
        return {'msg': 'email and password required'}, 400
    try:
        user = create_user(email, password, name)
    except ValueError as e:
        return {'msg': str(e)}, 400
    return UserSchema().dump(user), 201

@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    user = authenticate(data.get('email'), data.get('password'))
    if not user:
        return {'msg': 'invalid credentials'}, 401
    token = create_access_token(identity=user.id)
    return {'access_token': token}

@bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    uid = get_jwt_identity()
    user = User.query.get(uid)
    if not user:
        return {'msg': 'not found'}, 404
    return UserSchema().dump(user)
