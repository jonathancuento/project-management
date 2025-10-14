from typing import List, Optional, Dict
from app.extensions import db
from app.models.user import User, UserType


class UserRepository:

    @staticmethod
    def get_all() -> List[User]:
        return User.query.all()

    @staticmethod
    def get_all_paginated(page: int = 1, per_page: int = 50) -> Dict:
        paginated = User.query.paginate(page=page, per_page=per_page, error_out=False)
        return {
            'items': paginated.items,
            'total': paginated.total,
            'page': page,
            'per_page': per_page,
            'pages': paginated.pages,
            'has_next': paginated.has_next,
            'has_prev': paginated.has_prev
        }

    @staticmethod
    def get_by_id(user_id: int) -> Optional[User]:
        return User.query.get(user_id)

    @staticmethod
    def get_by_username(username: str) -> Optional[User]:
        return User.query.filter_by(username=username).first()

    @staticmethod
    def get_by_email(email: str) -> Optional[User]:
        return User.query.filter_by(email=email).first()

    @staticmethod
    def create(username: str, email: str, name: str, age: int, user_type: UserType, created_by: int) -> User:
        try:
            user = User(
                username=username,
                email=email,
                name=name,
                age=age,
                user_type=user_type,
                created_by=created_by,
                updated_by=created_by
            )
            db.session.add(user)
            db.session.commit()
            return user
        except Exception as e:
            db.session.rollback()
            raise e

    @staticmethod
    def update(user: User, username: Optional[str] = None, email: Optional[str] = None,
               name: Optional[str] = None, age: Optional[int] = None,
               user_type: Optional[UserType] = None, updated_by: Optional[int] = None) -> User:
        try:
            if username is not None:
                user.username = username
            if email is not None:
                user.email = email
            if name is not None:
                user.name = name
            if age is not None:
                user.age = age
            if user_type is not None:
                user.user_type = user_type
            if updated_by is not None:
                user.updated_by = updated_by

            db.session.commit()
            return user
        except Exception as e:
            db.session.rollback()
            raise e

    @staticmethod
    def delete(user: User) -> None:
        try:
            db.session.delete(user)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            raise e
