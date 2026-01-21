import pytest
from app import app

# Setup Flask test client
@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

# -----------------------------
# Test XSS / Script Injection
# -----------------------------
def test_xss_input(client):
    payload = '<script>alert("XSS")</script>'
    response = client.post('/', data={'message': payload})
    assert response.status_code == 200
    # The app should not crash and return a valid response
    assert b"Text not found in dataset" in response.data or b"Spam" in response.data or b"Safe" in response.data

# -----------------------------
# Test Malicious Inputs
# -----------------------------
@pytest.mark.parametrize("payload", [
    "' OR '1'='1",                  # SQL-like payload
    "<img src=x onerror=alert(1)>", # XSS-like payload
    "DROP TABLE users;",             # code injection
    "👍🔥💥",                          # emojis/unicode
])
def test_malicious_inputs(client, payload):
    response = client.post('/', data={'message': payload})
    assert response.status_code == 200
    assert b"Text not found in dataset" in response.data or b"Spam" in response.data or b"Safe" in response.data

# -----------------------------
# Test Empty Input
# -----------------------------
def test_empty_input(client):
    response = client.post('/', data={'message': ''})
    assert response.status_code == 200
    assert b"Text not found in dataset" in response.data
