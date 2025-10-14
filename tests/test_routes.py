import pytest
import json


def test_get_users(client):
    response = client.get('/users')

    assert response.status_code == 200
    assert isinstance(response.json, dict)
    assert 'users' in response.json
    assert isinstance(response.json['users'], list)


def test_get_single_user(client, sample_user):
    response = client.get(f'/users/{sample_user}')

    assert response.status_code == 200
    assert response.json['name'] == 'John Doe'


def test_get_user_not_found(client):
    response = client.get('/users/9999')

    assert response.status_code == 404


def test_create_user(client, sample_user):
    data = {
        'username': 'newuser',
        'email': 'new.user@example.com',
        'name': 'New User',
        'age': 25,
        'user_type': 'employee'
    }

    response = client.post(
        '/users',
        data=json.dumps(data),
        content_type='application/json',
        headers={'X-User-ID': str(sample_user)}
    )

    assert response.status_code == 201
    assert response.json['username'] == 'newuser'
    assert response.json['email'] == 'new.user@example.com'
    assert response.json['name'] == 'New User'


def test_get_projects(client):
    response = client.get('/projects')

    assert response.status_code == 200
    assert isinstance(response.json, dict)
    assert 'projects' in response.json
    assert isinstance(response.json['projects'], list)


def test_create_project(client, sample_user):
    data = {
        'name': 'New Project',
        'manager_id': sample_user
    }

    response = client.post(
        '/projects',
        data=json.dumps(data),
        content_type='application/json',
        headers={'X-User-ID': str(sample_user)}
    )

    assert response.status_code == 201
    assert response.json['name'] == 'New Project'


def test_get_tasks_for_project(client, sample_user):
    project_data = {
        'name': 'Task Test Project',
        'manager_id': sample_user
    }
    project_response = client.post(
        '/projects',
        data=json.dumps(project_data),
        content_type='application/json',
        headers={'X-User-ID': str(sample_user)}
    )
    project_id = project_response.json['id']

    response = client.get(f'/projects/{project_id}/tasks')

    assert response.status_code == 200
    assert isinstance(response.json, dict)
    assert 'tasks' in response.json
    assert isinstance(response.json['tasks'], list)


def test_create_task(client, sample_user):
    project_data = {
        'name': 'Task Test Project',
        'manager_id': sample_user
    }
    project_response = client.post(
        '/projects',
        data=json.dumps(project_data),
        content_type='application/json',
        headers={'X-User-ID': str(sample_user)}
    )
    project_id = project_response.json['id']

    task_data = {
        'title': 'New Task',
        'description': 'Task description',
        'responsible_id': sample_user
    }

    response = client.post(
        f'/projects/{project_id}/tasks',
        data=json.dumps(task_data),
        content_type='application/json',
        headers={'X-User-ID': str(sample_user)}
    )

    assert response.status_code == 201
    assert response.json['title'] == 'New Task'
