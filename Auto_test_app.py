import pytest
from app import app

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client

# -----------------------------
# AUTOMATED TEST CASES
# -----------------------------

def test_home_page_loads(client):
    """
    Check that the homepage loads successfully
    """
    response = client.get('/')
    assert response.status_code == 200

def test_spam_message_detection(client):
    """
    Automated test: Spam message is detected correctly
    """
    response = client.post('/', data={
        'message': 'You are a lucky winner! Click here to claim your prize'
    })
    assert response.status_code == 200
    assert b"Spam" in response.data or b"SYSTEM THREAT" in response.data

def test_safe_message_detection(client):
    """
    Automated test: Safe message is detected correctly
    """
    response = client.post('/', data={
        'message': 'Hello team, meeting schedule attached'
    })
    assert response.status_code == 200
    assert b"Safe" in response.data or b"SYSTEM SECURE" in response.data

def test_no_keyword_found(client):
    """
    Automated test: Message with no keywords
    """
    response = client.post('/', data={
        'message': 'abcdefg xyz'
    })
    assert response.status_code == 200
    assert b"Text not found in dataset" in response.data

def test_percentage_calculation(client):
    """
    Automated test: Percentages are calculated correctly
    """
    response = client.post('/', data={
        'message': 'winner free cash'
    })
    assert response.status_code == 200
    # Check that both Spam and Safe percentages appear in response
    assert b"%" in response.data

def test_enter_key_submission(client):
    """
    Automated test: Simulate Enter key submission
    (Just tests that POST works with Flask backend)
    """
    response = client.post('/', data={
        'message': 'urgent free offer'
    })
    assert response.status_code == 200
    assert b"Spam" in response.data
