# tests/test_health.py

import pytest
from app import app  # your Flask app is in app.py

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_health():
    response = app.test_client().get("/health")
    assert response.status_code == 200
