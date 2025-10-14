from flask import Flask
from app.config import Config
from app.extensions import db, cache, ma
from app.routes import users_bp, projects_bp, tasks_bp
from app.seed import seed_database

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    cache.init_app(app)
    ma.init_app(app)

    with app.app_context():
        db.create_all()
        # Seed initial manager user (functionality probably not needed in production, can be handled with feature flag)
        seed_database()

    app.register_blueprint(users_bp)
    app.register_blueprint(projects_bp)
    app.register_blueprint(tasks_bp)

    return app
