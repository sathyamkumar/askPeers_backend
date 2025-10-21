# app/__init__.py
from flask import Flask
from flask_cors import CORS
from .config import Config
from .extensions import db, migrate, jwt, ma

# Import route modules
from .routes import (
    auth as auth_routes,
    users as users_routes,
    questions as questions_routes,
    answers as answers_routes,
    votes as votes_routes,
    tags as tags_routes,
    search as search_routes,
    uploads as uploads_routes,
    notifications as notifications_routes
)

def create_app(config_object=None):
    app = Flask(__name__)
    app.config.from_object(config_object or Config)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    ma.init_app(app)

    # Enable Cross-Origin Resource Sharing (for frontend)
    CORS(app, resources={r"/api/*": {"origins": "*"}}, supports_credentials=True)

    # Register Blueprints
    # avoid name collision by setting unique blueprint names on register
    app.register_blueprint(users_routes.bp, url_prefix='/api/users', name='users_api')
    app.register_blueprint(auth_routes.bp, url_prefix='/api/auth', name='auth_api')
    app.register_blueprint(questions_routes.bp, url_prefix='/api/questions', name='questions_api')
    app.register_blueprint(answers_routes.bp, url_prefix='/api/answers')
    app.register_blueprint(votes_routes.bp, url_prefix='/api/votes')
    app.register_blueprint(tags_routes.bp, url_prefix='/api/tags')
    app.register_blueprint(search_routes.bp, url_prefix='/api/search')
    app.register_blueprint(uploads_routes.bp, url_prefix='/api/uploads')
    app.register_blueprint(notifications_routes.bp, url_prefix='/api/notifications')

    return app
