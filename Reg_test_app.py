import pytest
from app import app


@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as client:
        yield client


# ------------------------------------------------
# REGRESSION TEST CASES
# ------------------------------------------------

def test_home_page_loads():
    """
    Regression:
    Ensure homepage still opens
    """
    tester = app.test_client()
    response = tester.get('/')
    assert response.status_code == 200


def test_spam_message_detection(client):
    """
    Regression:
    Spam detection must still work
    """
    response = client.post('/', data={
        'message': 'You are a lucky winner click here for free prize'
    })

    assert response.status_code == 200
    assert b"Spam" in response.data or b"SYSTEM THREAT" in response.data


def test_safe_message_detection(client):
    """
    Regression:
    Safe detection must still work
    """
    response = client.post('/', data={
        'message': 'Hello team meeting schedule attached thanks'
    })

    assert response.status_code == 200
    assert b"Safe" in response.data or b"SYSTEM SECURE" in response.data


def test_no_keyword_found(client):
    """
    Regression:
    Unknown text must be handled
    """
    response = client.post('/', data={
        'message': 'abcdefg xyz'
    })

    assert response.status_code == 200
    assert b"Text not found in dataset" in response.data


def test_percentage_values_present(client):
    """
    Regression:
    Spam and safe percentages must appear
    """
    response = client.post('/', data={
        'message': 'free cash winner offer'
    })

    assert response.status_code == 200
    assert b"%" in response.data


def test_enter_key_submission_behavior(client):
    """
    Regression:
    Enter key triggers POST submission.
    Backend receives POST normally.
    """
    response = client.post('/', data={
        'message': 'urgent free cash offer'
    })

    assert response.status_code == 200
    assert b"Spam" in response.data
