import pytest
from app.services.users_service import UserService
from app.models.user import UserType


def test_get_all_users(app):
    with app.app_context():
        service = UserService()
        result = service.get_all_users()

        assert isinstance(result, dict)
        assert 'users' in result
        assert isinstance(result['users'], list)


def test_get_user_by_id_success(app, sample_user):
    with app.app_context():
        service = UserService()
        user_dict, error = service.get_user_by_id(sample_user)
        assert error is None
        assert user_dict is not None
        assert user_dict['name'] == 'John Doe'


def test_get_user_by_id_not_found(app):
    with app.app_context():
        service = UserService()
        user_dict, error = service.get_user_by_id(9999)

        assert user_dict is None
        assert error == 'User not found'


def test_create_user_success(app):
    with app.app_context():
        service = UserService()
        data = {
            'username': 'alicebrown',
            'email': 'alice.brown@example.com',
            'name': 'Alice Brown',
            'age': 28,
            'user_type': 'employee'
        }

        user_dict, error, status_code = service.create_user(data, created_by=1)

        assert error is None
        assert status_code == 201
        assert user_dict['username'] == 'alicebrown'
        assert user_dict['email'] == 'alice.brown@example.com'
        assert user_dict['name'] == 'Alice Brown'
        assert user_dict['user_type'] == 'employee'


def test_create_user_missing_fields(app):
    with app.app_context():
        service = UserService()
        data = {'name': 'Incomplete User'}

        user_dict, error, status_code = service.create_user(data, created_by=1)

        assert user_dict is None
        assert status_code == 400
        assert 'username' in error or 'email' in error


def test_create_user_invalid_type(app):
    with app.app_context():
        service = UserService()
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'name': 'Test User',
            'age': 30,
            'user_type': 'invalid_type'
        }

        user_dict, error, status_code = service.create_user(data, created_by=1)

        assert user_dict is None
        assert status_code == 400
        assert 'UserType' in error or 'invalid_type' in error


def test_validate_user_exists(app, sample_user):
    with app.app_context():
        service = UserService()

        assert service.validate_user_exists(sample_user) is True
        assert service.validate_user_exists(9999) is False


def test_get_user_type(app, sample_user):
    with app.app_context():
        service = UserService()
        user_type = service.get_user_type(sample_user)

        assert user_type == UserType.MANAGER
