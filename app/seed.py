from app.extensions import db
from app.models.user import User, UserType


def seed_database():
    existing_manager = User.query.filter_by(id=1).first()

    if not existing_manager:
        default_manager = User(
            id=1,
            username="admin",
            email="admin@example.com",
            name="Default Manager",
            age=30,
            user_type=UserType.MANAGER,
            created_by=None,
            updated_by=None
        )
        db.session.add(default_manager)
        db.session.commit()
        print("Default manager user created (ID=1, username: admin, email: admin@example.com)")
    else:
        print("Default manager user already exists (ID=1)")

