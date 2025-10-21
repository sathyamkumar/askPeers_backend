# app/services/auth_service.py
from werkzeug.security import generate_password_hash, check_password_hash
from ..models import User
from ..extensions import db

def create_user(email, password, name=None):
    if User.query.filter_by(email=email).first():
        raise ValueError("Email already registered")
    user = User(email=email, name=name, password_hash=generate_password_hash(password))
    db.session.add(user)
    db.session.commit()
    return user

def authenticate(email, password):
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return None
    return user
