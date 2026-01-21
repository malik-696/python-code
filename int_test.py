import pytest
from app import app   # import your Flask app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client


def test_home_page_loads(client):
    response = client.get('/')
    assert response.status_code == 200


def test_spam_message_detection(client):
    response = client.post('/', data={
        'message': 'You are a lucky winner! Click here to claim your prize'
    })

    assert response.status_code == 200
    assert b"Spam" in response.data


def test_safe_message_detection(client):
    response = client.post('/', data={
        'message': 'Hello team, meeting schedule is attached'
    })

    assert response.status_code == 200
    assert b"Safe" in response.data


def test_no_keyword_found(client):
    response = client.post('/', data={
        'message': 'abcdefg xyz'
    })

    assert response.status_code == 200
    assert b"Text not found in dataset" in response.data
