import pytest
from app.models.user import User, UserType
from app.models.project import Project
from app.models.task import Task
from app.extensions import db


def test_user_creation(app):
    with app.app_context():
        user = User(
            username='janesmith',
            email='jane.smith@example.com',
            name='Jane Smith',
            age=25,
            user_type=UserType.EMPLOYEE,
            created_by=1
        )

        assert user.username == 'janesmith'
        assert user.email == 'jane.smith@example.com'
        assert user.name == 'Jane Smith'
        assert user.age == 25
        assert user.user_type == UserType.EMPLOYEE


def test_user_to_dict(app):
    with app.app_context():
        user = User(
            username='bobjohnson',
            email='bob.johnson@example.com',
            name='Bob Johnson',
            age=35,
            user_type=UserType.MANAGER,
            created_by=1
        )
        db.session.add(user)
        db.session.commit()

        user_dict = user.to_dict()

        assert 'id' in user_dict
        assert user_dict['username'] == 'bobjohnson'
        assert user_dict['email'] == 'bob.johnson@example.com'
        assert user_dict['name'] == 'Bob Johnson'
        assert user_dict['age'] == 35
        assert user_dict['user_type'] == 'manager'


def test_project_creation(app, sample_user):
    with app.app_context():
        project = Project(
            name='Test Project',
            manager_id=sample_user,
            created_by=sample_user
        )

        assert project.name == 'Test Project'
        assert project.manager_id == sample_user


def test_project_to_dict(app, sample_user):
    with app.app_context():
        project = Project(
            name='API Project',
            manager_id=sample_user,
            created_by=sample_user
        )
        db.session.add(project)
        db.session.commit()

        project_dict = project.to_dict()

        assert 'id' in project_dict
        assert project_dict['name'] == 'API Project'
        assert 'tasks' not in project_dict
        assert 'members' not in project_dict


def test_task_creation(app, sample_user):
    with app.app_context():
        project = Project(
            name='Test Project',
            manager_id=sample_user,
            created_by=sample_user
        )
        db.session.add(project)
        db.session.commit()

        task = Task(
            title='Test Task',
            description='Task description',
            project_id=project.id,
            responsible_id=sample_user,
            created_by=sample_user
        )

        assert task.title == 'Test Task'
        assert task.description == 'Task description'
        assert task.project_id == project.id


def test_task_to_dict(app, sample_user):
    with app.app_context():
        project = Project(
            name='Test Project',
            manager_id=sample_user,
            created_by=sample_user
        )
        db.session.add(project)
        db.session.commit()

        task = Task(
            title='Feature Implementation',
            description='Implement new feature',
            project_id=project.id,
            responsible_id=sample_user,
            created_by=sample_user
        )
        db.session.add(task)
        db.session.commit()

        task_dict = task.to_dict()

        assert 'id' in task_dict
        assert task_dict['title'] == 'Feature Implementation'
        assert task_dict['description'] == 'Implement new feature'
        assert task_dict['project_id'] == project.id
