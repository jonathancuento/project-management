from datetime import datetime, timezone
from sqlalchemy import Enum
import enum
from app.extensions import db

class UserType(enum.Enum):
    MANAGER = "manager"
    EMPLOYEE = "employee"

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    name = db.Column(db.String(100), nullable=False, index=True)
    age = db.Column(db.Integer, nullable=False)
    user_type = db.Column(Enum(UserType), nullable=False, index=True)
    is_active = db.Column(db.Boolean, default=True, nullable=False, index=True)

    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)
    updated_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)

    managed_projects = db.relationship('Project', backref='manager', lazy=True, foreign_keys='Project.manager_id')
    assigned_tasks = db.relationship('Task', backref='responsible', lazy=True, foreign_keys='Task.responsible_id')
    project_memberships = db.relationship('ProjectMember', backref='user', lazy=True, foreign_keys='ProjectMember.user_id', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'name': self.name,
            'age': self.age,
            'user_type': self.user_type.value,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'created_by': self.created_by,
            'updated_at': self.updated_at.isoformat(),
            'updated_by': self.updated_by
        }
