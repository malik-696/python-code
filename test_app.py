import pytest
from app import app   # import your Flask app

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

# ✅ Test Home Page Loads
def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200

# ✅ Test Spam Detection
def test_spam_message(client):
    response = client.post('/', data={
        'message': 'You are a winner of free cash prize'
    })
    assert b'Spam' in response.data or b'SYSTEM THREAT' in response.data

# ✅ Test Safe Detection
def test_safe_message(client):
    response = client.post('/', data={
        'message': 'Project meeting schedule update'
    })
    assert b'Safe' in response.data or b'SYSTEM SECURE' in response.data

# ✅ Test Keyword Not Found
def test_not_found_message(client):
    response = client.post('/', data={
        'message': 'Good morning everyone'
    })
    assert b'Text not found in dataset' in response.data
