import pytest
import sys
import os
import json

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'app'))

from main import app, is_valid_username


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json()['status'] == 'healthy'


def test_create_user_valid(client):
    response = client.post('/user', json={'username': 'john_doe'})
    assert response.status_code == 201
    assert 'created successfully' in response.get_json()['message']


def test_create_user_missing_body(client):
    response = client.post('/user', json={})
    assert response.status_code == 400


def test_create_user_invalid_username_too_short(client):
    response = client.post('/user', json={'username': 'ab'})
    assert response.status_code == 422


def test_create_user_invalid_username_empty(client):
    response = client.post('/user', json={'username': ''})
    assert response.status_code == 422


def test_valid_username_formats():
    assert is_valid_username('john_doe') is True
    assert is_valid_username('User123') is True
    assert is_valid_username('ab') is False
    assert is_valid_username('') is False
    assert is_valid_username('a' * 21) is False
    assert is_valid_username('bad user!') is False
