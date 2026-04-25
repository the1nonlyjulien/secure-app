import pytest
import sys
import os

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


def test_create_user_valid(client):
    response = client.post('/user', json={'username': 'john_doe'})
    assert response.status_code == 201


def test_create_user_missing_body(client):
    response = client.post('/user', json={})
    assert response.status_code == 400


def test_empty_username_rejected(client):
    # FAILS: bug in is_valid_username allows empty string
    response = client.post('/user', json={'username': ''})
    assert response.status_code == 422


def test_valid_username_formats():
    assert is_valid_username('john_doe') is True
    # FAILS: empty string should be invalid but the bug makes it valid
    assert is_valid_username('') is False
