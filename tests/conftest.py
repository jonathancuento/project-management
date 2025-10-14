import pytest
from flask import Flask
from app.config import Config
from app.extensions import db, cache, ma
from app.routes import users_bp, projects_bp, tasks_bp
from app.models.user import User, UserType


@pytest.fixture
def app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config.update({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
    })

    db.init_app(app)
    cache.init_app(app)
    ma.init_app(app)

    app.register_blueprint(users_bp)
    app.register_blueprint(projects_bp)
    app.register_blueprint(tasks_bp)

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def sample_user(app):
    with app.app_context():
        user = User(
            username='johndoe',
            email='john.doe@example.com',
            name='John Doe',
            age=30,
            user_type=UserType.MANAGER,
            created_by=1,
            updated_by=1
        )
        db.session.add(user)
        db.session.commit()
        return user.id
